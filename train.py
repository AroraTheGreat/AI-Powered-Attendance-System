import cv2
import numpy as np
import os

recognizer = cv2.face.LBPHFaceRecognizer_create()
detector = cv2.CascadeClassifier("data/haarcascade_frontalface.xml")

faces = []
labels = []
label_map = {}
current_label = 0

for person in os.listdir("dataset"):
    label_map[current_label] = person
    for img in os.listdir(f"dataset/{person}"):
        img_path = f"dataset/{person}/{img}"
        image = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        faces.append(image)
        labels.append(current_label)
    current_label += 1

recognizer.train(faces, np.array(labels))
os.makedirs("model", exist_ok=True)
recognizer.save("model/face_model.yml")

print("Model trained successfully")
