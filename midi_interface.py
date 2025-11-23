import mido
import rtmidi

class MidiInterface:
    def __init__(self, port_name='TechnoMotion Virtual Port'):
        self.port_name = port_name
        self.output = None
        self.setup_virtual_port()

    def setup_virtual_port(self):
        try:
            # Create a virtual MIDI output port
            # Note: This works on Linux/macOS with rtmidi
            self.output = mido.open_output(self.port_name, virtual=True)
            print(f"Created virtual MIDI port: {self.port_name}")
        except Exception as e:
            print(f"Error creating virtual port: {e}")
            print("Attempting to open default output...")
            try:
                self.output = mido.open_output()
                print(f"Opened default MIDI output: {self.output.name}")
            except Exception as e2:
                print(f"Failed to open any MIDI output: {e2}")

    def send_note_on(self, channel, note, velocity=64):
        if self.output:
            msg = mido.Message('note_on', channel=channel, note=note, velocity=velocity)
            self.output.send(msg)

    def send_note_off(self, channel, note, velocity=64):
        if self.output:
            msg = mido.Message('note_off', channel=channel, note=note, velocity=velocity)
            self.output.send(msg)

    def send_cc(self, channel, control, value):
        if self.output:
            msg = mido.Message('control_change', channel=channel, control=control, value=value)
            self.output.send(msg)

    def close(self):
        if self.output:
            self.output.close()
