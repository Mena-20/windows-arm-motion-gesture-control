import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

# Initialize webcam
cap = cv2.VideoCapture(0)

def classify_gesture(landmarks):
    # Extract y-coordinates of finger tips
    tips = [8, 12, 16, 20]  # Index, Middle, Ring, Pinky fingertips
    fingers_open = 0

    for tip in tips:
        if landmarks[tip].y < landmarks[tip - 2].y:  # tip above knuckle
            fingers_open += 1

    # Thumb check
    if landmarks[4].x < landmarks[3].x:
        thumb_open = True
    else:
        thumb_open = False

    # Gesture Logic
    if fingers_open == 4 and thumb_open:
        return "Open Hand"
    elif fingers_open == 0 and not thumb_open:
        return "Fist"
    elif thumb_open and fingers_open == 0:
        return "Thumbs Up"
    else:
        return "Unknown"

with mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7) as hands:

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Convert to RGB for mediapipe
        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(img_rgb)

        gesture = "No Hand"

        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:

                # Draw hand landmarks
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                # Convert landmarks to list
                landmarks = hand_landmarks.landmark

                # Classify gesture
                gesture = classify_gesture(landmarks)

        # Display gesture text
        cv2.putText(frame, gesture, (10, 60), cv2.FONT_HERSHEY_SIMPLEX,
                    1.5, (0, 255, 0), 3)

        cv2.imshow("Hand Gesture Recognition", frame)

        if cv2.waitKey(1) == 27: # Press ESC to exit
            break

cap.release()
cv2.destroyAllWindows()
