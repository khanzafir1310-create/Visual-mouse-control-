"""
Virtual Mouse Control using Hand Gestures
-------------------------------------------
Controls the mouse cursor using your index finger and performs
clicks using pinch gestures (thumb + index / thumb + middle), all
detected via a standard webcam using MediaPipe Hands.

Controls:
    - Move index finger to move the mouse cursor.
    - Pinch thumb + index finger together -> Left Click.
    - Pinch thumb + middle finger together -> Right Click.
    - Press 'q' to quit.

Author: Built with Claude
"""

import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import time
import math

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
CAM_WIDTH, CAM_HEIGHT = 640, 480          # Webcam capture resolution
FRAME_REDUCTION = 100                     # Border margin (active tracking area)
SMOOTHENING = 5                           # Higher = smoother but more lag
CLICK_DISTANCE_THRESHOLD = 35             # Pixel distance to register a pinch
CLICK_COOLDOWN = 0.4                      # Seconds between allowed clicks

SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()
pyautogui.FAILSAFE = False                # Disable corner-abort safety (optional)

# ---------------------------------------------------------------------------
# MediaPipe setup
# ---------------------------------------------------------------------------
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7,
)

# Landmark indices we care about
INDEX_TIP = 8
THUMB_TIP = 4
MIDDLE_TIP = 12


def find_distance(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])


def main():
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAM_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_HEIGHT)

    prev_x, prev_y = 0, 0
    curr_x, curr_y = 0, 0

    last_left_click = 0
    last_right_click = 0

    prev_time = 0

    while True:
        success, frame = cap.read()
        if not success:
            print("Failed to grab frame from webcam.")
            break

        frame = cv2.flip(frame, 1)  # Mirror view
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb_frame)

        # Draw the active tracking rectangle
        cv2.rectangle(
            frame,
            (FRAME_REDUCTION, FRAME_REDUCTION),
            (CAM_WIDTH - FRAME_REDUCTION, CAM_HEIGHT - FRAME_REDUCTION),
            (255, 0, 255),
            2,
        )

        if results.multi_hand_landmarks:
            hand_landmarks = results.multi_hand_landmarks[0]
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            h, w, _ = frame.shape
            landmarks = []
            for lm_id, lm in enumerate(hand_landmarks.landmark):
                landmarks.append((int(lm.x * w), int(lm.y * h)))

            index_x, index_y = landmarks[INDEX_TIP]
            thumb_x, thumb_y = landmarks[THUMB_TIP]
            middle_x, middle_y = landmarks[MIDDLE_TIP]

            # ---- Move mouse based on index finger position ----
            mapped_x = np.interp(
                index_x, (FRAME_REDUCTION, CAM_WIDTH - FRAME_REDUCTION), (0, SCREEN_WIDTH)
            )
            mapped_y = np.interp(
                index_y, (FRAME_REDUCTION, CAM_HEIGHT - FRAME_REDUCTION), (0, SCREEN_HEIGHT)
            )

            curr_x = prev_x + (mapped_x - prev_x) / SMOOTHENING
            curr_y = prev_y + (mapped_y - prev_y) / SMOOTHENING

            pyautogui.moveTo(SCREEN_WIDTH - curr_x, curr_y)
            cv2.circle(frame, (index_x, index_y), 10, (255, 0, 255), cv2.FILLED)

            prev_x, prev_y = curr_x, curr_y

            # ---- Left click: thumb + index pinch ----
            left_dist = find_distance((thumb_x, thumb_y), (index_x, index_y))
            if left_dist < CLICK_DISTANCE_THRESHOLD:
                cv2.circle(frame, (index_x, index_y), 15, (0, 255, 0), cv2.FILLED)
                if time.time() - last_left_click > CLICK_COOLDOWN:
                    pyautogui.click()
                    last_left_click = time.time()

            # ---- Right click: thumb + middle pinch ----
            right_dist = find_distance((thumb_x, thumb_y), (middle_x, middle_y))
            if right_dist < CLICK_DISTANCE_THRESHOLD:
                cv2.circle(frame, (middle_x, middle_y), 15, (0, 0, 255), cv2.FILLED)
                if time.time() - last_right_click > CLICK_COOLDOWN:
                    pyautogui.click(button="right")
                    last_right_click = time.time()

        # ---- FPS counter ----
        curr_time = time.time()
        fps = 1 / (curr_time - prev_time) if prev_time else 0
        prev_time = curr_time
        cv2.putText(
            frame, f"FPS: {int(fps)}", (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2,
        )

        cv2.imshow("Virtual Mouse Control", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
