import mediapipe as mp
import cv2

class HandDetector:
    def __init__(self, max_num_hands=1, detection_confidence=0.6, tracking_confidence=0.5):
        self.mp_hands = mp.solutions.hands
        self.mp_drawing = mp.solutions.drawing_utils
        self.hands = self.mp_hands.Hands(
            max_num_hands=max_num_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence
        )

    def process(self, frame, draw=True):
        # frame: BGR image (OpenCV). Returns (results, annotated_frame)
        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(img_rgb)
        annotated = frame.copy()
        if results.multi_hand_landmarks and draw:
            for hand_landmarks in results.multi_hand_landmarks:
                self.mp_drawing.draw_landmarks(annotated, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
        return results, annotated

    def landmarks_to_pixels(self, landmarks, image_shape):
        # landmarks: one hand_landmarks; image_shape: (h, w, _)
        h, w = image_shape[:2]
        pts = []
        for i, lm in enumerate(landmarks.landmark):
            x_px, y_px = int(lm.x * w), int(lm.y * h)
            pts.append((i, x_px, y_px))
        return pts
