import cv2
import mediapipe as mp
import math

class HandTracker:
    def __init__(self, max_num_hands=2, min_detection_confidence=0.7, min_tracking_confidence=0.5):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=max_num_hands,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence
        )
        self.mp_draw = mp.solutions.drawing_utils

    def find_hands(self, img, draw=True):
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(img_rgb)
        
        if self.results.multi_hand_landmarks:
            if draw:
                for hand_lms in self.results.multi_hand_landmarks:
                    self.mp_draw.draw_landmarks(img, hand_lms, self.mp_hands.HAND_CONNECTIONS)
        return img

    def get_hand_data(self, img_width, img_height):
        """
        Returns a list of dictionaries, one for each detected hand.
        Each dict contains: 'type' (Left/Right), 'landmarks' (list of (x,y)), 'bbox' (x,y,w,h)
        """
        hands_data = []
        if self.results.multi_hand_landmarks:
            for i, hand_lms in enumerate(self.results.multi_hand_landmarks):
                # Determine handedness (Left/Right)
                # Note: MediaPipe assumes mirrored image by default for handedness? 
                # We'll check the classification.
                label = "Unknown"
                if self.results.multi_handedness:
                    label = self.results.multi_handedness[i].classification[0].label
                
                landmarks = []
                x_list = []
                y_list = []
                
                for lm in hand_lms.landmark:
                    cx, cy = int(lm.x * img_width), int(lm.y * img_height)
                    landmarks.append((cx, cy))
                    x_list.append(cx)
                    y_list.append(cy)
                
                xmin, xmax = min(x_list), max(x_list)
                ymin, ymax = min(y_list), max(y_list)
                bbox = (xmin, ymin, xmax - xmin, ymax - ymin)
                
                hands_data.append({
                    'label': label,
                    'landmarks': landmarks,
                    'bbox': bbox,
                    'raw_landmarks': hand_lms.landmark # Normalized coordinates
                })
        return hands_data

    def is_pinching(self, hand_data, finger_tip_idx=8, thumb_tip_idx=4, threshold=0.05):
        """
        Checks if the thumb and a specific finger are pinching.
        Threshold is in normalized distance (0.0 to 1.0).
        """
        lms = hand_data['raw_landmarks']
        thumb = lms[thumb_tip_idx]
        finger = lms[finger_tip_idx]
        
        distance = math.sqrt((thumb.x - finger.x)**2 + (thumb.y - finger.y)**2)
        return distance < threshold

    def get_normalized_position(self, hand_data, landmark_idx=8):
        """
        Returns the normalized (0.0-1.0) x, y of a specific landmark.
        """
        lm = hand_data['raw_landmarks'][landmark_idx]
        # Clamp values to 0-1
        x = max(0.0, min(1.0, lm.x))
        y = max(0.0, min(1.0, lm.y))
        return x, y
