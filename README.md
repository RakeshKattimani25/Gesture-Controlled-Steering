# 🎮 Gesture Controlled Racing Game Steering

A real-time Computer Vision project that allows a racing game to be controlled using hand gestures captured through a webcam. The system uses MediaPipe Hand Landmarker to track both hands and converts wrist movements into steering and driving controls.

---

## 📹 Demo

> Add your demo GIF or video here.

Example:

![Demo](assets/demo.gif)

---

## 📌 Features

- 🚗 Real-time gesture-based steering
- ↩️ Turn left and right using hand tilt
- ⬆️ Forward and reverse control using hand distance
- 📷 Webcam-based interaction
- ⚡ Low-latency performance
- 🧠 MediaPipe Hand Landmark detection
- 🎮 Keyboard automation using PyAutoGUI

---

## 🛠 Tech Stack

- Python
- OpenCV
- MediaPipe Tasks API
- PyAutoGUI
- NumPy

---

## 📂 Project Structure

```
Gesture-Controlled-Steering/
│
├── assets/
│   ├── demo.gif
│   └── thumbnail.png
│
├── models/
│   └── hand_landmarker.task
│
├── src/
│   ├── main.py
│   └── utils.py
│
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/Gesture-Controlled-Steering.git
```

### 2. Navigate to the project

```bash
cd Gesture-Controlled-Steering
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Download the MediaPipe model

Download the **hand_landmarker.task** model and place it inside the **models** folder.

---

## ▶️ Running the Project

```bash
python src/main.py
```

---

## 🎮 Controls

| Hand Gesture | Game Action |
|--------------|------------|
| Tilt hands left | Turn Left |
| Tilt hands right | Turn Right |
| Hands apart | Move Forward |
| Hands close together | Reverse |

---

## 🧠 How It Works

1. Capture webcam frames using OpenCV.
2. Detect both hands using MediaPipe Hand Landmarker.
3. Extract wrist landmarks.
4. Calculate wrist height difference for steering.
5. Calculate wrist distance for forward and reverse movement.
6. Convert gestures into keyboard inputs using PyAutoGUI.
7. Send steering commands to the racing game in real time.

---

## 📈 Future Improvements

- Steering smoothing
- Adjustable sensitivity
- Gesture-based braking
- Gesture-based acceleration
- Support for multiple games
- Graphical User Interface (GUI)

---

## 📸 Screenshots

Add screenshots here.

Example:

![Gameplay](screenshots/gameplay.png)

---

## 👨‍💻 Author

**Rakesh Kattimani**

LinkedIn:
https://www.linkedin.com/in/rakesh-kattimani-9b7356253/

GitHub:
https://github.com/RakeshKattimani25

---

## ⭐ If you like this project

Please consider giving it a ⭐ on GitHub.