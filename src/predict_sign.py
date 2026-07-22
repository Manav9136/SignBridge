import cv2
import mediapipe as mp
import joblib
import pyttsx3
sentence = []

# Load trained model
model = joblib.load("models/sign_model.pkl")

# MediaPipe setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()

mp_draw = mp.solutions.drawing_utils

# Open webcam
camera = cv2.VideoCapture(0)

# Create a large/fullscreen window
cv2.namedWindow("SignBridge Prediction", cv2.WINDOW_NORMAL)

# Option A: Fullscreen
cv2.setWindowProperty(
    "SignBridge Prediction",
    cv2.WND_PROP_FULLSCREEN,
    cv2.WINDOW_FULLSCREEN
)

engine = pyttsx3.init()

last_spoken = ""

last_prediction = ""
prediction_count = 0
stable_prediction = ""
sentence = []

while True:

    success, frame = camera.read()

    if not success:
        break

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect hands
    results = hands.process(rgb_frame)

    # If hand is detected
    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            # Draw landmarks
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            # Store landmark coordinates
            data = []

            for landmark in hand_landmarks.landmark:
                data.extend([
                    landmark.x,
                    landmark.y,
                    landmark.z
                ])

            prediction = model.predict([data])[0]

            probabilities = model.predict_proba([data])[0]

            confidence = max(probabilities) * 100

            if prediction == last_prediction:
                prediction_count += 1
            else:
                last_prediction = prediction
                prediction_count = 1

            if prediction_count >= 5:

                stable_prediction = last_prediction

                if len(sentence) == 0 or sentence[-1] != stable_prediction:
                    sentence.append(stable_prediction)

            print(f"{stable_prediction} ({confidence:.1f}%)")

            # Display prediction on screen
            cv2.putText(
                frame,
                f"{stable_prediction} ({confidence:.1f}%)",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                "Sentence: " + " ".join(sentence),
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 0),
                2
            )

    # Show webcam
    cv2.imshow("SignBridge Prediction", frame)

    key = cv2.waitKey(1) & 0xFF

    # Speak sentence
    if key == ord('s'):

        if len(sentence) > 0:

            text = " ".join(sentence)

            engine.say(text)
            engine.runAndWait()

            # Clear sentence after speaking
            sentence.clear()

    # Clear sentence manually
    if key == ord('c'):
        sentence.clear()

    # Quit
    if key == ord('q'):
        break

# Cleanup
camera.release()
cv2.destroyAllWindows()