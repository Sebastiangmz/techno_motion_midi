from midi_interface import MidiInterface

class TechnoLogic:
    def __init__(self, midi_interface: MidiInterface):
        self.midi = midi_interface
        self.active_notes = {} # Track active notes to send Note Off
        
        # Configuration
        self.xy_channel = 0 # MIDI Channel 1
        self.trigger_channel = 1 # MIDI Channel 2
        
        # Mapping: Gesture -> MIDI Note
        self.trigger_map = {
            'pinch_index': 36, # Kick
            'pinch_middle': 38, # Snare
            'pinch_ring': 42, # Closed Hi-Hat
            'pinch_pinky': 46  # Open Hi-Hat
        }
        
        # State tracking to avoid re-triggering on every frame
        self.trigger_state = {
            'pinch_index': False,
            'pinch_middle': False,
            'pinch_ring': False,
            'pinch_pinky': False
        }

    def process_hand(self, hand_data, hand_tracker):
        """
        Process a single hand's data and send MIDI events.
        """
        label = hand_data['label']
        
        # Mode 1: XY Controller (Right Hand usually, or based on label)
        # Let's say Right Hand is XY, Left Hand is Triggers for now, or both.
        # For simplicity, let's make Right Hand = XY, Left Hand = Triggers.
        
        if label == 'Right':
            self._process_xy_mode(hand_data, hand_tracker)
        elif label == 'Left':
            self._process_trigger_mode(hand_data, hand_tracker)
        else:
            # If unknown, maybe do XY on both?
            pass

    def _process_xy_mode(self, hand_data, hand_tracker):
        # Use Index Finger Tip for XY
        x, y = hand_tracker.get_normalized_position(hand_data, landmark_idx=8)
        
        # Map X (0-1) to MIDI CC 0-127
        # Invert Y because screen Y is top-down, but usually we want up=high value
        cc_x = int(x * 127)
        cc_y = int((1.0 - y) * 127)
        
        # Send CC 16 (General Purpose 1) for X, CC 17 for Y
        self.midi.send_cc(self.xy_channel, 16, cc_x)
        self.midi.send_cc(self.xy_channel, 17, cc_y)

    def _process_trigger_mode(self, hand_data, hand_tracker):
        # Check for pinches
        fingers = [
            ('pinch_index', 8),
            ('pinch_middle', 12),
            ('pinch_ring', 16),
            ('pinch_pinky', 20)
        ]
        
        for name, tip_idx in fingers:
            is_pinching = hand_tracker.is_pinching(hand_data, finger_tip_idx=tip_idx)
            
            # Edge detection: Only trigger on False -> True transition
            if is_pinching and not self.trigger_state[name]:
                note = self.trigger_map[name]
                self.midi.send_note_on(self.trigger_channel, note, 100)
                self.trigger_state[name] = True
                print(f"Trigger: {name} (Note {note})")
            
            elif not is_pinching and self.trigger_state[name]:
                note = self.trigger_map[name]
                self.midi.send_note_off(self.trigger_channel, note)
                self.trigger_state[name] = False
