import cv2
import mediapipe as mp
import csv

csv_file = open("dataset/dataset.csv", "a", newline="")
csv_writer = csv.writer(csv_file)

# MediaPipe Hand Detection
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()

# Drawing Utility
mp_draw = mp.solutions.drawing_utils

# Open Webcam
camera = cv2.VideoCapture(0)

while True:

    success, frame = camera.read()

    if not success:
        break

    # Convert BGR → RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect Hands
    results = hands.process(rgb_frame)

    # Draw Hand Landmarks
    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            # Print every landmark
            data = []

            for landmark in hand_landmarks.landmark:
                data.extend([
                    landmark.x,
                    landmark.y,
                    landmark.z
            ])

    cv2.imshow("SignBridge", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('h'):
        csv_writer.writerow(["Hello"] + data)
        print("✅ Hello saved!")

    if key == ord('y'):
        csv_writer.writerow(["Yes"] + data)
        print("✅ Yes saved!")

    if key == ord('n'):
        csv_writer.writerow(["No"] + data)
        print("✅ No saved!")

    if key == ord('t'):
        csv_writer.writerow(["Thank You"] + data)
        print("✅ Thank You saved!")
        
    if key == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
csv_file.close()