
import cv2
import numpy as np
import os
import glob

from mediapipe.tasks.python.vision.hand_landmarker import (
    HandLandmarker,
    HandLandmarkerOptions,
)
from mediapipe.tasks.python.core.base_options import BaseOptions
from mediapipe.tasks.python.vision.core import image as mp_image


class HandTracker:
    """Hand tracker using the `mediapipe.tasks` HandLandmarker and a
    `hand_landmarker.task` or compatible TFLite model located in the
    project or `models/` folder.
    """

    def __init__(self):
        # Locate model
        model_path = None
        search_paths = ["hand_landmarker.task", "hand_landmarker.tflite"]
        search_paths += glob.glob(os.path.join("models", "**", "hand*"), recursive=True)
        search_paths += glob.glob(os.path.join("**", "hand*"), recursive=True)

        for p in search_paths:
            if os.path.isfile(p) and (p.endswith(".task") or p.endswith(".tflite")):
                model_path = p
                break

        if model_path is None:
            raise RuntimeError(
                "No hand landmarker model file found. Place `hand_landmarker.task` or a compatible TFLite in the project or ./models/."
            )

        base_options = BaseOptions(model_asset_path=model_path)
        options = HandLandmarkerOptions(base_options=base_options, num_hands=1)
        self.hands_task = HandLandmarker.create_from_options(options)

    def extract(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        try:
            mp_img = mp_image.Image(mp_image.ImageFormat.SRGB, rgb)
            result = self.hands_task.detect(mp_img)
            if result and result.hand_landmarks:
                landmarks = result.hand_landmarks[0]
                vector = []
                for lm in landmarks:
                    vector.extend([lm.x, lm.y, lm.z])
                return np.array(vector)
        except Exception as e:
            print("HandTracker detect error:", e)
        return None

    def close(self):
        if self.hands_task is not None:
            try:
                self.hands_task.close()
            except Exception:
                pass
