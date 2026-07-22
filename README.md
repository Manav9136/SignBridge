# 🤟 SignBridge

SignBridge is a real-time sign language recognition system developed using Python, OpenCV, MediaPipe, and Machine Learning.

The main goal of this project is to help bridge the communication gap between people who use sign language and those who do not. The system recognizes hand gestures through a webcam, converts them into text, forms a sentence, and can speak the sentence using text-to-speech.

---

## Features

- Real-time hand detection
- Hand landmark extraction using MediaPipe
- Machine learning-based sign recognition
- Confidence score for each prediction
- Sentence formation
- Text-to-Speech conversion
- Easy keyboard controls

---

## Technologies Used

- Python
- OpenCV
- MediaPipe
- Scikit-learn
- Joblib
- pyttsx3

---

## Project Structure

```text
SignBridge/
│
├── dataset/
├── models/
├── src/
├── requirements.txt
├── README.md
└── .gitignore
```

---

## How to Run

1. Clone this repository.

2. Install the required libraries.

```bash
pip install -r requirements.txt
```

3. Run the project.

```bash
python src/predict_sign.py
```

---

## Keyboard Controls

- **S** → Speak the current sentence
- **C** → Clear the current sentence
- **Q** → Quit the application

---

## Future Improvements

In the future, I would like to:

- Add support for more sign language gestures.
- Improve recognition accuracy using deep learning.
- Develop a user-friendly graphical interface.
- Support complete alphabet and number recognition.

---

## About Me

I developed this project as part of my learning journey in Artificial Intelligence and Computer Vision. Through this project, I gained practical experience with hand landmark detection, machine learning, real-time prediction, and text-to-speech systems.

Thank you for visiting my project!