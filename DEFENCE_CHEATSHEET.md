# Defence cheat-sheet

## 1. The 1-minute explanation (learn this by heart)
> "Our project is a **hand gesture classifier**. It looks at a photo of a hand and says if it shows **rock, paper, scissors or thumbs-up**. This is useful for touch-free control, for example of a TV or a car screen.
> We took about **400 photos of our own hands at home**, about 100 per gesture, with different rooms, light, angles and both hands.
> We resized them to **224 by 224 pixels**, normalized them, and used **augmentation** (flip, rotation, crop, brightness) to get more variety.
> We trained **two models in PyTorch**: a **small CNN from scratch** and **ResNet18 with transfer learning**. Both had the same data, epochs and settings.
> On the **test set**, ResNet18 got **__ % accuracy** and the small CNN **__ %**. ResNet18 is better because it was already trained on 1.2 million ImageNet images.
> Most mistakes were **rock vs thumbs-up**, because both are a closed fist.
> Finally, we made a **Gradio app** that works on new photos and the webcam."

Fill in your numbers: ResNet18 ___ %, small CNN ___ %, macro F1 ___ / ___, test images ___ .

## 2. Key numbers to remember
| What | Value |
|---|---|
| Classes | 4: rock, paper, scissors, thumbs_up |
| Photos | about 400 own photos (__ exactly) |
| Split | 70 % train / 15 % val / 15 % test |
| Image size | 224 × 224 px (loaded at 256 × 256, random crop to 224) |
| Epochs, batch | 15 epochs, batch 32 |
| Optimizer | Adam, weight decay 1e-4, cosine schedule |
| Learning rate | CNN 1e-3, ResNet18 1e-4 |
| Small CNN | 4 conv blocks (32-64-128-256), about 0.39 M parameters |
| ResNet18 | 18 layers, about 11.2 M parameters, ImageNet pre-trained |
| Loss | cross-entropy |
| Best epoch chosen by | validation accuracy |

## 3. Simple definitions
- **CNN (convolutional neural network):** a network that slides small filters (3 × 3) over the image to find patterns: first edges, then shapes like fingers, then whole gestures.
- **Convolution:** a small window of weights multiplied over every part of the image; it detects one pattern (an edge, a curve).
- **ReLU:** sets negative values to 0; adds non-linearity so the network can learn complex shapes.
- **Max pooling:** keeps the biggest value in each 2 × 2 window; makes the image smaller and the model less sensitive to small shifts.
- **Batch normalization:** rescales the outputs of a layer during training; training becomes faster and more stable.
- **Dropout:** randomly turns off 30 % of neurons during training; prevents memorising (overfitting).
- **Softmax:** turns the 4 outputs into probabilities that add up to 100 %.
- **Cross-entropy loss:** big when the model gives a low probability to the correct class; training makes it small.
- **Adam:** an optimizer that changes weights using the gradient, with its own step size for each weight.
- **Learning rate:** how big a step the optimizer takes.
- **Epoch:** one pass over all training images.
- **Transfer learning:** take a model already trained on a big dataset (ImageNet) and retrain it for our task. It already knows general features, so it needs little data.
- **Fine-tuning:** continue training the pre-trained weights with a small learning rate.
- **Overfitting:** the model memorises the training photos and works worse on new ones. Sign: train accuracy high, validation accuracy much lower.
- **Augmentation:** random changes to training images (flip, rotate, crop, brightness) to create variety.

## 4. Metrics in one line each
- **Accuracy** = correct / all. OK because our classes are balanced.
- **Precision** (for rock) = of all photos predicted rock, how many really are rock.
- **Recall** (for rock) = of all real rock photos, how many we found.
- **F1** = harmonic mean of precision and recall: 2·P·R / (P + R).
- **Macro F1** = average F1 of the 4 classes, each class equal.
- **Confusion matrix** = table, rows are true classes, columns are predicted. The diagonal is correct; off-diagonal shows which classes get confused.

## 5. Likely questions and answers

**Q: Why did you choose this topic?**
A: It is a real problem (touch-free control), we could make all the data ourselves at home, and the result is easy to show live with a webcam.

**Q: Why do you need train, validation AND test sets?**
A: Train to learn the weights. Validation to choose the best epoch and settings. Test only once at the end, so the score is honest on images the model never influenced.

**Q: Why 224 × 224?**
A: CNNs need one fixed size. 224 × 224 is the size ResNet18 was trained on, and it keeps enough detail of the fingers while being fast.

**Q: Why normalization with those numbers?**
A: They are the mean and standard deviation of ImageNet. ResNet18 learned with them, so we must use the same. We used it for the small CNN too, so both models get the same input.

**Q: Why did you use Otsu thresholding if the model does not use it?**
A: As an analysis step. It showed the hand can be separated on a plain background but not on a busy one, so we decided to give the CNN the full colour image instead of a binary mask.

**Q: Why Gaussian blur?**
A: It removes noise. We use random blur as augmentation so the model also works on blurry webcam frames.

**Q: Why augmentation only on training data?**
A: Validation and test must look like real photos so the score is honest. Augmentation is only to give the model more variety while learning.

**Q: Is horizontal flip OK for gestures?**
A: Yes, a flipped right hand looks like a left hand, and the gesture stays the same. (It would not be OK for, say, letters or left/right arrows.)

**Q: Why is ResNet18 better?**
A: It was pre-trained on 1.2 million images, so it already knows edges, skin and shapes. We only have a few hundred photos, which is too little to learn everything from scratch, so the small CNN overfits more.

**Q: Is the comparison fair if the learning rates differ?**
A: Yes. Everything else is the same. A pre-trained network needs a small learning rate so it does not destroy its learned features; a random network needs a bigger one to learn at all. Each got the learning rate that suits it.

**Q: When would you choose the small CNN?**
A: When speed and size matter more than accuracy, for example on a cheap phone or microcontroller. It is about 29 times smaller.

**Q: What is overfitting and did it happen?**
A: The model memorises training images. We see it when train accuracy is much higher than validation accuracy. _Point at your curves: the small CNN gap is bigger._ We fought it with augmentation, dropout, weight decay and choosing the best validation epoch.

**Q: Which classes are confused and why?**
A: _Look at your confusion matrix._ Usually rock and thumbs-up, because both are a closed fist and the thumb can be hidden. Scissors with fingers close together can look like a fist or a thin palm.

**Q: Show a failure and explain it.**
A: _Open the error-analysis figure._ "Here thumbs-up was predicted as rock with 71 %, because the thumb points at the camera, so from the front it looks like a fist."

**Q: How would you improve the model?**
A: More photos from more people and rooms, more hard cases (side view, dark), a "no gesture" class, and a hand detector to crop the hand first.

**Q: What are the limitations?**
A: Only 2 people's hands, a few rooms, one hand per photo, no "no gesture" class. Some train and test photos are similar because they were taken in bursts, so the real accuracy on new people is probably lower.

**Q: How many parameters does each model have and why the difference?**
A: Small CNN about 0.39 M, ResNet18 about 11.2 M. ResNet18 is much deeper (18 layers) with more filters per layer.

**Q: What is a residual connection (ResNet)?**
A: A shortcut that adds a block's input to its output. It lets gradients flow through deep networks, so very deep networks can be trained.

**Q: Did you freeze layers?**
A: No, we fine-tuned the whole network with a small learning rate (1e-4). Freezing all layers except the last is another option; it is faster but usually a bit less accurate.

**Q: What does global average pooling do in your CNN?**
A: It averages each of the 256 feature maps to one number, so we get 256 values for the final layer. It uses far fewer parameters than flattening.

**Q: How does the demo work?**
A: Gradio gets the photo, we fix rotation, resize to 224 × 224, normalize exactly like the test images, run the best model, and show the softmax probabilities of the 4 classes.

**Q: Why is accuracy alone not enough?**
A: It hides which class is weak. F1 per class and the confusion matrix show exactly where the model fails.

**Q: What did you do yourself and what did AI help with?**
A: _Answer honestly, the same as in your AI log._

## 6. Defence tips
- Open the notebook **with outputs already run**, and the demo link working, before your turn. Gradio links expire after about 72 hours, so run it again on the day.
- Have **3–5 new photos** ready (not in the dataset) to show the demo, plus the webcam.
- Know where in the notebook each part is: data → preprocessing → split → models → training curves → test metrics → errors → demo.
- If you do not know an answer, say what you do know and how you would check it.
