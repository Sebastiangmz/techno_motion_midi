import cv2
import time
from hand_tracker import HandTracker
from midi_interface import MidiInterface
from techno_logic import TechnoLogic

def main():
    # 1. Setup
    print("Initializing Techno Motion MIDI...")
    
    # MIDI
    midi = MidiInterface()
    
    # Logic
    logic = TechnoLogic(midi)
    
    # Hand Tracker
    tracker = HandTracker()
    
    # Camera
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    print("System Ready. Press 'q' to quit.")
    print("Right Hand: XY Control (Filter/Resonance)")
    print("Left Hand: Pinch to Trigger Drums")

    p_time = 0

    try:
        while True:
            success, img = cap.read()
            if not success:
                print("Failed to read from camera.")
                break

            # Flip image for mirror effect
            img = cv2.flip(img, 1)
            h, w, c = img.shape

            # 2. Track Hands
            img = tracker.find_hands(img)
            hands_data = tracker.get_hand_data(w, h)

            # 3. Process Logic & MIDI
            for hand in hands_data:
                logic.process_hand(hand, tracker)
                
                # Visual Debug
                bbox = hand['bbox']
                cv2.rectangle(img, (bbox[0], bbox[1]), (bbox[0]+bbox[2], bbox[1]+bbox[3]), (255, 0, 255), 2)
                cv2.putText(img, hand['label'], (bbox[0], bbox[1]-10), cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 255), 2)

            # 4. UI & FPS
            c_time = time.time()
            fps = 1 / (c_time - p_time) if (c_time - p_time) > 0 else 0
            p_time = c_time
            
            cv2.putText(img, f'FPS: {int(fps)}', (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, (0, 255, 0), 3)
            cv2.putText(img, "Techno Motion MIDI", (10, 30), cv2.FONT_HERSHEY_PLAIN, 1.5, (0, 255, 255), 2)

            # 5. Display
            cv2.imshow("Techno Motion", img)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except KeyboardInterrupt:
        print("Interrupted by user.")
    finally:
        # Cleanup
        cap.release()
        cv2.destroyAllWindows()
        midi.close()
        print("Cleaned up resources.")

if __name__ == "__main__":
    main()
