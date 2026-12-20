# Report: Hand Gesture Classifier

**Team:** _Student 1_, _Student 2_
**Course:** Machine Learning and CV Algorithms, Final Project

> Replace everything in _italics_ with your own words and numbers from the notebook. Keep it short: 2–4 pages.

## 1. Problem
We classify a photo of a hand into one of 4 gestures: rock, paper, scissors, thumbs_up. Gesture recognition is used for touch-free control (smart TVs, car screens, presentations, games), and it is useful when you cannot or do not want to touch a device (cooking, medical settings, accessibility).
Task type: image classification, 4 classes.

## 2. Data
- **Own data:** _N_ photos taken with _phone models_ in _number_ rooms of our homes, by both team members, left and right hands. _n_ per class.
- **Public data:** _none / HaGRID: N images_.
- **How we took them:** 30–60 cm from the camera, different backgrounds, light and angles (see `PHOTO_GUIDE.md`).
- **Split:** 70 / 15 / 15 % train / validation / test, stratified, seed 42 → _a_ / _b_ / _c_ images.
- _Insert the "images per class" bar chart and the sample grid._

## 3. Preprocessing and why
| Step | Why |
|---|---|
| EXIF rotation fix | Phone photos store rotation in metadata; without it some hands are sideways. |
| Resize to 224 × 224 px | Phone photos are 3000–4000 px and different sizes; CNNs need one size; ResNet18 was trained on 224 × 224. |
| ImageNet normalization | Stable training; required by the pre-trained ResNet18; same for both models to be fair. |
| Gaussian blur 5 × 5 | Removes noise; random blur augmentation prepares the model for blurry webcam frames. |
| Otsu threshold (analysis) | Shows that the hand can be separated from a plain background, but not from a busy one, so we keep colour images as input. |
| Augmentation (train only) | Few images; random crop, flip, rotation ±15°, colour jitter and blur reduce overfitting. |

_Insert the preprocessing figure (original, resized, blur, histogram, Otsu) and the augmentation figure._

## 4. Models
- **Model A, Small CNN (from scratch):** 4 × [Conv 3×3, BatchNorm, ReLU, MaxPool] with 32/64/128/256 filters, global average pooling, dropout 0.3, linear layer. About 0.39 M parameters.
- **Model B, ResNet18 (transfer learning):** pre-trained on ImageNet, last layer replaced by a 4-class layer, whole network fine-tuned. About 11.2 M parameters.

**Fair comparison:** same split, same augmentation, 15 epochs, batch 32, Adam (weight decay 1e-4), cosine learning-rate schedule, cross-entropy loss, best epoch chosen by validation accuracy. Learning rate 1e-3 for the CNN and 1e-4 for ResNet18, because a pre-trained network needs smaller steps.

_Insert the loss and accuracy curves._

## 5. Results on the test set
| Model | Accuracy | Macro F1 | Parameters | Training time | ms per image |
|---|---|---|---|---|---|
| Small CNN | | | 0.39 M | | |
| ResNet18 | | | 11.2 M | | |

Per-class F1 (best model): rock _ , paper _ , scissors _ , thumbs_up _
_Insert both confusion matrices._

**Which is better and why:** _ResNet18 is better by X percentage points. It starts from features learned on 1.2 million images, so with our few hundred photos it only has to learn the last step. The small CNN learns everything from scratch, and its curves show more overfitting (train accuracy much higher than validation). The small CNN is about 29 times smaller and faster, which matters on weak devices._

## 6. Error analysis
_Insert the misclassified-images figure. For each (or the most typical) mistake write one line:_
| Image | True | Predicted (confidence) | Why it failed |
|---|---|---|---|
| _IMG_0412_ | _thumbs_up_ | _rock (71 %)_ | _thumb points at the camera and is hidden_ |
| | | | |

**Patterns:** _for example, most mistakes are rock ↔ thumbs_up (both closed fists) and photos in a dark room._
**How to fix:** _more photos of these hard cases, more people, more brightness augmentation._

## 7. Demo
Gradio app in the notebook: upload a photo or use the webcam, it shows the probability of each gesture. Tested on _N_ new photos taken on a different day that were not in the dataset: _k_ of _N_ correct.
_Insert a screenshot of the demo._

## 8. Limitations and mistakes
- Only 2 people and a few rooms → may not generalise to other hands, skin tones, lighting.
- Photos taken in short bursts → some train and test photos are similar, so the test score is probably a bit optimistic.
- No "no gesture" class → the model always picks one of the 4, even for an empty photo.
- One hand per photo only.
- _Mistakes we made during the project, for example: forgot the EXIF rotation at first, so some photos were sideways; first learning rate for ResNet18 was too high._

## 9. Conclusion
_One paragraph: what we built, the main number, what we learned._
