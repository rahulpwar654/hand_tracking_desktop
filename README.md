# Hand Tracking Desktop Control

Control your desktop with hand gestures using a webcam. The project uses **MediaPipe Hand Landmarker** (tasks API) for real-time hand tracking and an **ONNX** neural-network classifier to map gestures to system actions (volume, media keys, screenshots, and more).

---

## Project Structure

```
hand_tracking_desktop/
├── camera.py               # Webcam capture wrapper
├── collect_data.py         # Collect labelled hand-landmark samples
├── command_engine.py       # Maps gesture IDs → desktop actions (pyautogui)
├── gesture_classifier.py   # ONNX-based gesture classifier
├── landmark_extractor.py   # HandTracker – MediaPipe tasks HandLandmarker
├── main.py                 # Main loop: capture → detect → classify → execute
├── train_model.py          # Train MLP classifier and export to ONNX
├── requirements.txt        # Python dependencies
├── model/
│   └── hand_landmarker.task   # MediaPipe hand landmarker model (required)
└── models/
    └── gesture_model.onnx     # Trained gesture classifier (generated)
```

---

## Prerequisites

- **Python 3.10 – 3.13** (tested on 3.13)
- A working **webcam**
- **Windows** (media-key and brightness hotkeys are Windows-specific; other platforms may need adjustments in `command_engine.py`)

---

## Setup

### 1. Clone the repository

```bash
git clone <repo-url>
cd hand_tracking_desktop
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate  # macOS / Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Hand Landmarker model

The project needs a `hand_landmarker.task` file.  
It is already included at `model/hand_landmarker.task`. If it is missing, download it from the [MediaPipe solutions page](https://developers.google.com/mediapipe/solutions/vision/hand_landmarker#models) and place it in the project root or the `model/` folder.

---

## Usage

The workflow has three steps: **collect data → train model → run**.

### Step 1 – Collect gesture data

```bash
python collect_data.py
```

You will be prompted for:
- **Gesture label number** – an integer ID (e.g. `0` for Volume Up, `1` for Volume Down, …).
- **Number of samples** – how many frames to record for that gesture.

Hold the gesture in front of the webcam. Samples are appended to `gesture_dataset.csv`.  
Repeat this step for **each gesture** you want to train.

### Step 2 – Train the classifier

```bash
python train_model.py
```

This will:
1. Load `gesture_dataset.csv`.
2. Train a two-layer MLP (128 → 64 neurons, 500 iterations).
3. Print test accuracy.
4. Save the sklearn model as `gesture_model.pkl`.
5. Export the ONNX model to `models/gesture_model.onnx`.

### Step 3 – Run the app

```bash
python main.py
```

A webcam window titled **"Hand Control"** will open. Every other frame is processed:
1. Hand landmarks are detected via MediaPipe.
2. Landmarks are fed to the ONNX classifier.
3. The predicted gesture triggers a desktop action.

Press **`q`** to quit.

---

## Supported Gestures

| Gesture ID | Action                    |
|:----------:|---------------------------|
| 0          | Volume Up                 |
| 1          | Volume Down               |
| 2          | Play / Pause (Space)      |
| 3          | Mute / Unmute             |
| 4          | Next Track                |
| 5          | Previous Track            |
| 6          | Brightness Up *           |
| 7          | Brightness Down *         |
| 8          | Screenshot (Win+PrtSc)    |
| 9          | Switch Window (Alt+Tab)   |
| 10         | Close Window (Alt+F4)     |
| 11         | Minimize Window (Win+Down)|
| 12         | Scroll Up                 |
| 13         | Scroll Down               |
| 14         | Enter                     |
| 15         | Escape                    |

\* Brightness keys use `Fn+F6/F7` by default — adjust in `command_engine.py` to match your keyboard.

To add a new gesture, assign the next available ID, collect data with `collect_data.py`, retrain, and add a corresponding block in `CommandEngine.execute()`.

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `AttributeError: module 'mediapipe' has no attribute 'solutions'` | Expected on MediaPipe ≥ 0.10.22 — this project already uses the tasks API exclusively. |
| `No hand landmarker model file found` | Download `hand_landmarker.task` and place it in the project root or `model/` directory. |
| `FileNotFoundError: models/gesture_model.onnx` | Run `python train_model.py` first to generate the ONNX model. |
| Brightness keys don't work | Edit `command_engine.py` gestures 6/7 to use the correct hotkey for your laptop. |

---

## License

This project is provided as-is for educational purposes.
