
import cv2
import numpy as np
import pandas as pd
import glob
import os
import sys

from mediapipe.tasks.python.vision.hand_landmarker import (
    HandLandmarker,
    HandLandmarkerOptions,
)
from mediapipe.tasks.python.core.base_options import BaseOptions
from mediapipe.tasks.python.vision.core import image as mp_image


label = int(input("Enter gesture label number: "))
samples = int(input("How many samples to collect? "))

# Tasks-based HandLandmarker setup (requires hand_landmarker.task or TFLite)
search_paths = ["hand_landmarker.task", "hand_landmarker.tflite"]
search_paths += glob.glob(os.path.join("models", "**", "hand*"), recursive=True)
search_paths += glob.glob(os.path.join("**", "hand*"), recursive=True)

model_path = None
for p in search_paths:
    if os.path.isfile(p) and (p.endswith(".task") or p.endswith(".tflite")):
        model_path = p
        break

if model_path is None:
    print("No hand landmarker model file found in the project.")
    print("Place a `hand_landmarker.task` or compatible TFLite model in this folder or ./models/")
    print("You can download the task model from the MediaPipe examples or export one from the repository.")
    sys.exit(1)

base_options = BaseOptions(model_asset_path=model_path)
options = HandLandmarkerOptions(base_options=base_options, num_hands=1)
hands_task = HandLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0)

dataset = []

while len(dataset) < samples:
    ret, frame = cap.read()
    if not ret:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # mediapipe.tasks API: wrap numpy array as a mediapipe Image
    vector = None
    try:
        mp_img = mp_image.Image(mp_image.ImageFormat.SRGB, rgb)
        result = hands_task.detect(mp_img)
        if result and result.hand_landmarks:
            landmarks = result.hand_landmarks[0]
            vector = []
            for lm in landmarks:
                vector.extend([lm.x, lm.y, lm.z])
    except Exception as e:
        print('Error running HandLandmarker:', e)
        break

    if vector is not None:
        vector.append(label)
        dataset.append(vector)
        print(f"Collected: {len(dataset)}")

    cv2.imshow("Collecting Data", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

if hands_task is not None:
    hands_task.close()

df = pd.DataFrame(dataset)
df.to_csv("gesture_dataset.csv", mode='a', header=False, index=False)

print("Data saved!")
