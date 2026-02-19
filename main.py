
import cv2
from camera import Camera
from landmark_extractor import HandTracker
from gesture_classifier import GestureClassifier
from command_engine import CommandEngine

camera = Camera()
tracker = HandTracker()
classifier = GestureClassifier("models/gesture_model.onnx")
engine = CommandEngine()

frame_count = 0

while True:
    frame = camera.read()
    if frame is None:
        break

    frame_count += 1

    # Process every 2nd frame for performance
    if frame_count % 2 == 0:
        features = tracker.extract(frame)

        if features is not None:
            gesture = classifier.predict(features)
            engine.execute(gesture)

    cv2.imshow("Hand Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
# Close any resources held by the tracker (works for both APIs).
try:
    tracker.close()
except Exception:
    pass
cv2.destroyAllWindows()
