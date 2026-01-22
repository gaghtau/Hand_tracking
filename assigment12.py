import cv2
import mediapipe as mp


mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_drawing = mp.solutions.drawing_utils


TIP_IDS = [4, 8, 12, 16, 20]

def count_fingers(hand_landmarks):
    """
    Считает поднятые пальцы по landmark координатам.
    Возвращает число 0..5
    """
    lm = hand_landmarks.landmark

    fingers = []




    if lm[TIP_IDS[0]].x > lm[TIP_IDS[0] - 1].x:
        fingers.append(1)
    else:
        fingers.append(0)



    for i in range(1, 5):
        if lm[TIP_IDS[i]].y < lm[TIP_IDS[i] - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    return sum(fingers)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break


    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:

            mp_drawing.draw_landmarks(
                frame, hand_landmarks, mp_hands.HAND_CONNECTIONS
            )


            fingers_count = count_fingers(hand_landmarks)


            cv2.putText(frame, f"Fingers: {fingers_count}", (30, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.6, (0, 255, 0), 3)

    cv2.imshow("Hand Tracking - Assignment 12", frame)


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
