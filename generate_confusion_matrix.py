import os
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array

# Define test data path and emotion labels
test_dir = "models/test"
emotion_labels = ["angry", "disgust", "fear", "happy", "neutral", "sad", "surprise"]

# Image size (same as used during training)
IMG_SIZE = (48, 48)

# Load test images and labels
X_test = []
y_test = []

for idx, label in enumerate(emotion_labels):
    folder_path = os.path.join(test_dir, label)
    for img_name in os.listdir(folder_path):
        img_path = os.path.join(folder_path, img_name)
        img = load_img(img_path, target_size=IMG_SIZE, color_mode="grayscale")
        img_array = img_to_array(img) / 255.0
        X_test.append(img_array)
        y_test.append(idx)

X_test = np.array(X_test)
y_test = np.array(y_test)

# One-hot encode labels
y_test_onehot = np.eye(len(emotion_labels))[y_test]

# Load trained model
model = load_model("models/emotion_model.h5")

# Predict
y_pred = model.predict(X_test)
y_pred_classes = np.argmax(y_pred, axis=1)
y_true_classes = np.argmax(y_test_onehot, axis=1)

# Generate and plot confusion matrix
cm = confusion_matrix(y_true_classes, y_pred_classes)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=emotion_labels)
disp.plot(cmap=plt.cm.Blues)
plt.title("Confusion Matrix of Emotion Classification")
plt.savefig("assets/confusion_matrix.png")
plt.show()
