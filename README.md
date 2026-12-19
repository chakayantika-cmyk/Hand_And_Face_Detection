# Real-Time Face and Body Landmark Detection

## Overview

This project implements a real-time face, hand, and upper-body landmark detection system using Python, OpenCV, and MediaPipe. It utilizes a webcam to capture live video and detects facial landmarks, hand joints, and shoulder positions, displaying the results through a visual landmark overlay.

The system provides an interactive computer vision application for real-time human landmark tracking and visualization.

## Features

- Real-time face landmark detection and facial mesh visualization.
- Hand detection and tracking for both left and right hands.
- Visualization of hand joints and finger connections.
- Upper-body pose detection with shoulder landmark tracking.
- Live webcam feed with landmark overlays.
- Customizable landmark colors and drawing styles.
- Mirrored webcam output for a natural viewing experience.
- Lightweight processing using OpenCV and MediaPipe.

## Technologies Used

- **Python 3.12** – Core programming language.
- **OpenCV** – Webcam capture, image processing, and visualization.
- **MediaPipe** – Face mesh, hand landmark, and pose detection frameworks.

## Project Structure

```text
Face_And_Body_Detector/
│
├── Face_And_body_detector.py
├── README.md
└── requirements.txt
```

## Installation

### 1. Install Python

Install Python 3.12 from the official website:

https://www.python.org/downloads/

Ensure Python is added to your system PATH during installation.

### 2. Clone the Repository

```bash
git clone https://github.com/chakayantika-cmyk/Face_And_Body_Detector.git
```

Navigate to the project directory:

```bash
cd Face_And_Body_Detector
```

### 3. Install Dependencies

Install the required libraries using pip:

```bash
python -m pip install opencv-python mediapipe
```

Alternatively, install the dependencies from the requirements file:

```bash
pip install -r requirements.txt
```

## Usage

Run the Python application:

```bash
python Face_And_body_detector.py
```

The webcam will open and display real-time face, hand, and upper-body landmark detection.

Press the **Q** key to terminate the application and close the webcam window.

## Detection Components

### Face Landmark Detection

MediaPipe Face Mesh detects facial landmarks and generates a mesh representation of facial geometry, including facial contours and feature connections.

### Hand Landmark Detection

MediaPipe Hands identifies hand landmarks and tracks finger joints, fingertips, and palm connections for both hands.

### Upper-Body Pose Detection

MediaPipe Pose identifies human body landmarks, including shoulder positions, enabling basic upper-body pose visualization.

## Applications

- Computer vision experimentation and learning.
- Real-time human landmark tracking.
- Gesture recognition development.
- Human-computer interaction research.
- Foundation for posture monitoring and movement analysis.
- Educational demonstrations of machine learning and vision-based tracking.

## Future Improvements

- Full-body pose estimation and tracking.
- Gesture recognition and classification.
- Facial expression analysis.
- FPS counter and performance optimization.
- Background segmentation and replacement.
- Landmark-based movement and posture analysis.
- Integration with machine learning-based interaction systems.

## Requirements

- Python 3.12
- OpenCV
- MediaPipe
- Webcam
- Windows, Linux, or macOS environment with compatible dependencies

## Author

**Chakayantika Cmyk**

## License

This project is intended for educational and development purposes. A formal license can be added to the repository to define usage, modification, and distribution permissions.
