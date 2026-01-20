# MediaPipe Mouse Control

Control your mouse cursor using eye tracking or hand gestures! This project uses computer vision and MediaPipe to provide hands-free mouse control through your webcam.

## Features

### 👁️ Eye Tracking Mouse Control (`eye.py`)
- **Cursor Movement**: Move your mouse cursor by looking around the screen
- **Click Detection**: Blink to perform a mouse click
- **Real-time Tracking**: Smooth and responsive eye tracking using MediaPipe Face Mesh

### ✋ Hand Gesture Mouse Control (`hand.py`)
- **Cursor Movement**: Control the cursor by moving your index finger
- **Pinch to Click**: Touch your thumb and index finger together to click
- **Smooth Tracking**: Advanced smoothing algorithm for stable cursor movement
- **Visual Feedback**: See your hand landmarks and gesture recognition in real-time

## Demo

Both programs provide a live video feed showing the tracking points and gestures being detected.

## Requirements

- Python 3.7+
- Webcam
- macOS, Windows, or Linux

## Installation

1. Clone this repository:
```bash
git clone https://github.com/farhaan-arshad/mouse-control-.git
cd mouse-control-
```

2. Create a virtual environment (recommended):
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install required packages:
```bash
pip install opencv-python mediapipe pyautogui
```

## Usage

### Eye Tracking Mode
```bash
python eye.py
```
- Look around to move the cursor
- Blink to click
- Press `Ctrl+C` in the terminal to exit

### Hand Gesture Mode
```bash
python hand.py
```
- Move your index finger to control the cursor
- Pinch your thumb and index finger together to click
- Press `q` to quit

## How It Works

### Eye Tracking (`eye.py`)
- Uses MediaPipe Face Mesh to detect 478 facial landmarks
- Tracks iris landmarks (474-478) to determine gaze direction
- Monitors eyelid landmarks (145, 159) to detect blinks
- Maps eye position to screen coordinates for cursor control

### Hand Tracking (`hand.py`)
- Uses MediaPipe Hands to detect 21 hand landmarks
- Tracks index finger tip (landmark 8) for cursor movement
- Calculates distance between thumb tip (landmark 4) and index finger tip
- Triggers click when distance is below threshold (pinch gesture)
- Applies smoothing to reduce jitter

## Configuration

### Adjusting Click Sensitivity

**Eye Tracking**: Edit the blink threshold in `eye.py`:
```python
if (left[0].y - left[1].y) < 0.004:  # Decrease for less sensitive, increase for more
```

**Hand Tracking**: Edit the pinch distance in `hand.py`:
```python
if distance < 40:  # Increase for easier clicking, decrease for harder
```

### Smoothing Factor

Adjust cursor smoothness in `hand.py`:
```python
smoothing = 5  # Higher = smoother but slower, Lower = faster but jittery
```

## Troubleshooting

- **Cursor too sensitive/jumpy**: Increase the smoothing factor in `hand.py`
- **Clicks not registering**: Adjust the distance threshold or blink threshold
- **Poor tracking**: Ensure good lighting and position yourself clearly in frame
- **Webcam not found**: Check that your webcam is connected and not being used by another application

## Safety Note

⚠️ **Important**: These programs control your actual mouse cursor and can perform clicks. Use with caution and ensure you can easily stop the program (keep terminal accessible or remember the quit keys).

## Dependencies

- **OpenCV (`cv2`)**: Computer vision and webcam capture
- **MediaPipe**: Face mesh and hand tracking models
- **PyAutoGUI**: Mouse control automation

## Future Improvements

- [ ] Add right-click and drag functionality
- [ ] Implement scroll gestures
- [ ] Add calibration mode for better accuracy
- [ ] Support multiple monitors
- [ ] Add on-screen controls to pause/resume tracking
- [ ] Record and playback gesture macros

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- Built with [MediaPipe](https://google.github.io/mediapipe/) by Google
- Uses [OpenCV](https://opencv.org/) for image processing
- Mouse control via [PyAutoGUI](https://pyautogui.readthedocs.io/)

## Author

Created with ❤️ by [Farhaan Arshad](https://github.com/farhaan-arshad)

---

**Note**: This is an experimental project for educational purposes. For accessibility needs, consider professional assistive technology solutions.
