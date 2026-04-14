import torch
import torchvision.models as models
import torchvision.transforms as transforms
from PIL import Image
import os
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load pre-trained model
model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)
model = torch.nn.Sequential(*list(model.children())[:-1])
model.eval()

# Image transform
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
])

# 🔹 Feature extraction
def extract_features(image_path):
    image = Image.open(image_path).convert("RGB")
    image = transform(image).unsqueeze(0)

    with torch.no_grad():
        features = model(image)

    return features.flatten().numpy()


# 🔹 Load dataset
def load_dataset(image_folder):
    image_paths = []
    features_list = []

    for file in os.listdir(image_folder):
        path = os.path.join(image_folder, file)

        if file.lower().endswith(('.png', '.jpg', '.jpeg')):
            try:
                features = extract_features(path)
                image_paths.append(path)
                features_list.append(features)
            except Exception as e:
                print(f"Error processing {file}: {e}")

    return image_paths, features_list


# 🔹 Similarity function (IMPORTANT)
def find_similar(query_features, features_list, image_paths, top_k=5):
    similarities = []

    for i, features in enumerate(features_list):
        sim = cosine_similarity(
            query_features.reshape(1, -1),
            features.reshape(1, -1)
        )[0][0]

        similarities.append((image_paths[i], sim))

    similarities.sort(key=lambda x: x[1], reverse=True)

    return similarities[:top_k]