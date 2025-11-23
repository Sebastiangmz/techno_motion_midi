# Techno Motion MIDI

A gesture-based MIDI controller built with Python, OpenCV, and MediaPipe. Control FL Studio (or any DAW) using hand movements captured by your webcam.

## Features

*   **XY Mode (Right Hand)**: Control MIDI CC parameters (e.g., Filter Cutoff, Resonance) by moving your index finger.
*   **Trigger Mode (Left Hand)**: Trigger drum samples (Kick, Snare, Hi-Hats) by pinching your fingers.
*   **Virtual MIDI Port**: Creates a virtual MIDI port automatically for easy DAW integration.

## Requirements

*   Python 3.10 or 3.11 (MediaPipe compatibility)
*   Webcam
*   FL Studio (or other DAW)

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/YOUR_USERNAME/techno_motion_midi.git
    cd techno_motion_midi
    ```

2.  Create a virtual environment and install dependencies:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install opencv-python mediapipe mido python-rtmidi
    ```

## Usage

1.  Run the application:
    ```bash
    python main.py
    ```

2.  Open your DAW (e.g., FL Studio).
3.  Go to MIDI Settings and enable "TechnoMotion Virtual Port".
4.  Start moving your hands!

## Controls

*   **Right Hand Index Finger**:
    *   X Axis: CC 16
    *   Y Axis: CC 17
*   **Left Hand Pinches**:
    *   Index + Thumb: Note 36 (C3)
    *   Middle + Thumb: Note 38 (D3)
    *   Ring + Thumb: Note 42 (F#3)
    *   Pinky + Thumb: Note 46 (A#3)
