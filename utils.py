import torch 
from torchvision import models, transforms
from PIL import Image
import torch.nn.functional as F
from collections import OrderedDict

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

def load_model(model_path):
    model = models.densenet121(weights=None)  
    model.classifier = torch.nn.Linear(model.classifier.in_features, 2) 
    model.to(device)
    model.eval()

    state_dict = torch.load(model_path, map_location=device)
    new_state_dict = OrderedDict()
    for k, v in state_dict.items():
        name = k.replace("module.", "")  
        new_state_dict[name] = v

    model.load_state_dict(new_state_dict, strict=False)
    return model

def preprocess_image(image: Image.Image):
    transform = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485,0.456,0.406], std=[0.229,0.224,0.225])
    ])
    img_tensor = transform(image).unsqueeze(0).to(device)
    return img_tensor

def predict(model, image: Image.Image):
    img_tensor = preprocess_image(image)
    with torch.no_grad():
        outputs = model(img_tensor)
        probs = F.softmax(outputs, dim=1)
        confidence, pred_idx = torch.max(probs, 1)
        confidence = confidence.item()
        pred_idx = pred_idx.item()

    classes = ['Healthy', 'LSD']
    return classes[pred_idx], confidence
