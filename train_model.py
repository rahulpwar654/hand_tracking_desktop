
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score
import joblib
import skl2onnx
from skl2onnx.common.data_types import FloatTensorType

# Load dataset (CSV with 63 landmark columns + label column)
data = pd.read_csv("gesture_dataset.csv")

X = data.iloc[:, :-1].values
y = data.iloc[:, -1].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = MLPClassifier(hidden_layer_sizes=(128, 64), max_iter=500)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, pred))

# Save sklearn model
joblib.dump(model, "gesture_model.pkl")

# Convert to ONNX
initial_type = [('float_input', FloatTensorType([None, X.shape[1]]))]
onnx_model = skl2onnx.convert_sklearn(model, initial_types=initial_type)

with open("models/gesture_model.onnx", "wb") as f:
    f.write(onnx_model.SerializeToString())

print("Model exported to ONNX successfully!")
