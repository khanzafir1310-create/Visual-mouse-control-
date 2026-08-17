# Virtual Mouse Control ✋🖱️

Control your computer's mouse using just your **hand and fingers**, tracked
live through your webcam using [MediaPipe](https://developers.google.com/mediapipe)
and [OpenCV](https://opencv.org/), with cursor control handled by
[PyAutoGUI](https://pyautogui.readthedocs.io/).

## ✨ Features

- **Cursor movement** — move your index finger to move the mouse pointer.
- **Left click** — pinch your thumb and index finger together.
- **Right click** — pinch your thumb and middle finger together.
- Live webcam preview with hand landmark overlay and FPS counter.
- Smoothened cursor motion (no jitter).

## 🖥️ Requirements

- Python 3.9 – 3.11 (MediaPipe does not yet support all newer Python versions)
- A working webcam

## 🚀 Setup (VS Code)

1. **Clone or open this folder in VS Code.**

2. **Create a virtual environment** (recommended):

   ```bash
   python -m venv venv
   ```

   Activate it:

   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app:**

   ```bash
   python virtual_mouse.py
   ```

5. Press **`q`** in the webcam window to quit at any time.

## ⚙️ Configuration

Open `virtual_mouse.py` and tweak the constants near the top of the file:

| Variable | Purpose |
|---|---|
| `FRAME_REDUCTION` | Size of the border margin that defines the "active" tracking zone inside the webcam frame. |
| `SMOOTHENING` | Higher values = smoother but slightly more laggy cursor motion. |
| `CLICK_DISTANCE_THRESHOLD` | How close your fingertips must be (in pixels) to register a pinch/click. |
| `CLICK_COOLDOWN` | Minimum time between two clicks, to avoid accidental double-clicks. |

## 🛠️ Troubleshooting

- **Webcam not detected** — try changing `cv2.VideoCapture(0)` to `1` or `2` in `virtual_mouse.py`.
- **Laggy tracking** — lower your webcam resolution (`CAM_WIDTH`, `CAM_HEIGHT`) or close other apps using the camera.
- **MediaPipe install errors** — make sure you're using Python 3.9–3.11; MediaPipe wheels aren't published for every Python version.

## 📦 Project Structure

```
virtual-mouse-control/
├── virtual_mouse.py     # Main application
├── requirements.txt     # Python dependencies
├── README.md             # This file
└── .gitignore
```

## 📄 License

MIT License — free to use, modify, and distribute.
