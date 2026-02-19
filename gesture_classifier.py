
import onnxruntime as ort
import numpy as np

class GestureClassifier:
    def __init__(self, model_path):
        self.session = ort.InferenceSession(model_path)
        self.input_name = self.session.get_inputs()[0].name

    def predict(self, features):
        features = features.astype(np.float32)
        features = features.reshape(1, -1)
        result = self.session.run(None, {self.input_name: features})
        return int(np.argmax(result[0]))
