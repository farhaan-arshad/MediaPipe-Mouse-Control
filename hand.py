import cv2
import mediapipe as mp
import pyautogui
import math

cam = cv2.VideoCapture(0)

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Get screen size
screen_w, screen_h = pyautogui.size()

# Smoothing factors
smoothing = 5
prev_x, prev_y = 0, 0


def calculate_distance(p1, p2):
    return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)


while True:
    # Read frame from webcam
    success, frame = cam.read()
    if not success:
        continue

    # Flip the frame horizontally for a more intuitive experience
    frame = cv2.flip(frame, 1)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    frame_h, frame_w, _ = frame.shape

    # Check if hand is detected
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Draw hand landmarks
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Get index finger tip coordinates (landmark 8)
            index_finger_tip = hand_landmarks.landmark[8]
            x = int(index_finger_tip.x * frame_w)
            y = int(index_finger_tip.y * frame_h)

            # Mark index finger tip with a circle
            cv2.circle(frame, (x, y), 10, (0, 255, 0), cv2.FILLED)

            # Convert to screen coordinates with smoothing
            screen_x = prev_x + (screen_w / frame_w * x - prev_x) / smoothing
            screen_y = prev_y + (screen_h / frame_h * y - prev_y) / smoothing
            prev_x, prev_y = screen_x, screen_y

            # Move mouse pointer
            pyautogui.moveTo(screen_x, screen_y)

            # Get index finger tip and thumb tip for click detection
            thumb_tip = hand_landmarks.landmark[4]
            thumb_x = int(thumb_tip.x * frame_w)
            thumb_y = int(thumb_tip.y * frame_h)

            # Mark thumb tip with a circle
            cv2.circle(frame, (thumb_x, thumb_y), 10, (0, 255, 255), cv2.FILLED)

            # Calculate distance between thumb and index finger
            distance = calculate_distance((x, y), (thumb_x, thumb_y))

            # Draw line between index finger and thumb
            cv2.line(frame, (x, y), (thumb_x, thumb_y), (255, 0, 0), 2)

            # If index finger and thumb are close, perform a click
            if distance < 40:  # Threshold value, adjust as needed
                cv2.circle(frame, ((x + thumb_x) // 2, (y + thumb_y) // 2), 10, (0, 0, 255), cv2.FILLED)
                pyautogui.click()
                pyautogui.sleep(0.5) #delay between clicks

    cv2.imshow('Hand Controlled Mouse', frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()