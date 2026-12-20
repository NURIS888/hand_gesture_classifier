# Hand Gesture Classifier ✋✊✌️👍

A computer vision system that recognises 4 hand gestures from a photo: **rock**, **paper**, **scissors** and **thumbs_up**.
We compare a **small CNN trained from scratch** with **ResNet18 transfer learning** in PyTorch, and show a **Gradio demo** for new photos and the webcam.

Team: _Student 1_, _Student 2_ · Course: Machine Learning and CV Algorithms

## Files
| File | What it is |
|---|---|
| `hand_gesture_classifier.ipynb` | The whole project: data, preprocessing, training, evaluation, error analysis, demo. |
| `PHOTO_GUIDE.md` | How we took our own photos. |
| `REPORT.md` | The project report. |
| `AI_LOG.md` | Log of how we used AI tools. |
| `DEFENCE_CHEATSHEET.md` | Notes for the oral defence. |

## Data
- **Own photos:** _N_ phone photos of our own hands, taken at home (_n_ per class), see `PHOTO_GUIDE.md`.
- **Public data:** _none_ / _HaGRID, N images_.
- Split: 70 % train, 15 % validation, 15 % test (stratified, seed 42).
- Dataset link: _Google Drive link to the `gestures` folder_

## How to run (Google Colab, no installation needed)
1. Upload the `gestures` folder to Google Drive as `MyDrive/gestures` (one sub-folder per class).
2. Open `hand_gesture_classifier.ipynb` in [Google Colab](https://colab.research.google.com) (File → Upload notebook).
3. Runtime → Change runtime type → **T4 GPU**.
4. Runtime → **Run all**. Allow Google Drive access when asked.
5. Training takes about 3–6 minutes for both models on a T4 GPU with about 400 photos.
6. At the end, the Gradio cell prints a public link `https://xxxx.gradio.live`. Open it, upload a photo or use the webcam.

No Google Drive? Set `USE_DRIVE = False` in section 1 and upload `gestures.zip` instead. Then download the model files at the end.

## Trained models
Saved by the notebook to `MyDrive/gesture_models/`:
- `resnet18.pth` (about 45 MB)
- `small_cnn.pth` (about 1.6 MB)

Download link: _Google Drive link to `gesture_models`_

Load a model:
```python
ckpt = torch.load('resnet18.pth', map_location='cpu')
model = make_resnet18(len(ckpt['classes']), pretrained=False)   # function from the notebook
model.load_state_dict(ckpt['state_dict']); model.eval()
```

## Method in short
- **Preprocessing:** fix phone rotation (EXIF), resize to 224 × 224 px, ImageNet normalization, Gaussian blur and Otsu threshold (shown as analysis), augmentation for training only (random crop, flip, rotation ±15°, colour jitter, random blur).
- **Model A:** small CNN, 4 conv blocks, about 0.39 M parameters, trained from scratch (lr 1e-3).
- **Model B:** ResNet18 pre-trained on ImageNet, new 4-class head, full fine-tuning (lr 1e-4), about 11.2 M parameters.
- **Same for both:** split, augmentation, 15 epochs, batch 32, Adam, cosine schedule, best epoch chosen on validation accuracy.
- **Metrics:** accuracy, precision, recall, F1 per class, macro F1, confusion matrix, on the test set only.

## Results (fill in)
| Model | Test accuracy | Macro F1 | Parameters | Training time |
|---|---|---|---|---|
| Small CNN | | | 0.39 M | |
| ResNet18 | | | 11.2 M | |

## Requirements
Everything is preinstalled in Colab except `gradio` and `pillow-heif`, which the first cell installs. To run locally: Python 3.10+, `torch torchvision opencv-python scikit-learn matplotlib pillow gradio pillow-heif`.
