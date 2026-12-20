"""Gradio demo for the hand gesture classifier (Hugging Face Spaces or local).

Put ONE trained model file next to this script:
  resnet18.pth   or   small_cnn.pth
(both are saved by the notebook to MyDrive/gesture_models/).
"""
import os
import torch
import torch.nn as nn
from torchvision import transforms, models
from PIL import Image, ImageOps
import gradio as gr

IMG_SIZE, CACHE_SIZE = 224, 256
MEAN, STD = [0.485, 0.456, 0.406], [0.229, 0.224, 0.225]


class SmallCNN(nn.Module):
    def __init__(self, num_classes):
        super().__init__()
        def block(c_in, c_out):
            return nn.Sequential(nn.Conv2d(c_in, c_out, 3, padding=1), nn.BatchNorm2d(c_out),
                                 nn.ReLU(inplace=True), nn.MaxPool2d(2))
        self.features = nn.Sequential(block(3, 32), block(32, 64), block(64, 128), block(128, 256))
        self.pool = nn.AdaptiveAvgPool2d(1)
        self.classifier = nn.Sequential(nn.Flatten(), nn.Dropout(0.3), nn.Linear(256, num_classes))

    def forward(self, x):
        return self.classifier(self.pool(self.features(x)))


def make_resnet18(num_classes):
    m = models.resnet18(weights=None)
    m.fc = nn.Linear(m.fc.in_features, num_classes)
    return m


HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.exists(os.path.join(HERE, 'resnet18.pth')):
    MODEL_FILE, MODEL_NAME = 'resnet18.pth', 'ResNet18 (transfer learning)'
elif os.path.exists(os.path.join(HERE, 'small_cnn.pth')):
    MODEL_FILE, MODEL_NAME = 'small_cnn.pth', 'Small CNN (from scratch)'
else:
    raise FileNotFoundError('Put resnet18.pth or small_cnn.pth next to app.py')

ckpt = torch.load(os.path.join(HERE, MODEL_FILE), map_location='cpu')
CLASSES = ckpt['classes']
model = make_resnet18(len(CLASSES)) if MODEL_FILE == 'resnet18.pth' else SmallCNN(len(CLASSES))
model.load_state_dict(ckpt['state_dict'])
model.eval()

# exactly the same preprocessing as the validation/test images in the notebook
tf = transforms.Compose([transforms.Resize((IMG_SIZE, IMG_SIZE)), transforms.ToTensor(),
                         transforms.Normalize(MEAN, STD)])


@torch.no_grad()
def predict(img):
    if img is None:
        return {}
    img = ImageOps.exif_transpose(img).convert('RGB').resize((CACHE_SIZE, CACHE_SIZE), Image.BILINEAR)
    prob = torch.softmax(model(tf(img).unsqueeze(0)), dim=1)[0]
    return {c: float(p) for c, p in zip(CLASSES, prob)}


demo = gr.Interface(
    fn=predict,
    inputs=gr.Image(type='pil', sources=['upload', 'webcam'], label='Show a gesture'),
    outputs=gr.Label(num_top_classes=len(CLASSES), label='Prediction'),
    title='✋ Hand Gesture Classifier',
    description=f'Model: {MODEL_NAME}. Show rock, paper, scissors or thumbs-up. '
                'Keep one hand in the middle of the frame, about 30–60 cm from the camera.',
)

if __name__ == '__main__':
    demo.launch()
