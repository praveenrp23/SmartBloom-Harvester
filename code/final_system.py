"""Detect, decide, actuate. Run: python code/final_system.py [image]"""
import os
import sys
import time

import serial
from dotenv import load_dotenv

from harvest_decision import analyze

load_dotenv()

SERIAL_PORT = os.getenv("ARDUINO_PORT", "COM3")
BAUD_RATE = 9600


def connect_arduino():
    try:
        board = serial.Serial(port=SERIAL_PORT, baudrate=BAUD_RATE, timeout=0.1)
    except serial.SerialException:
        print(f"[INFO] No Arduino on {SERIAL_PORT}. Running in SIMULATION MODE.")
        return None
    time.sleep(2)  # wait for the Arduino to reset
    print(f"[OK] Arduino connected on {SERIAL_PORT}")
    return board


def main():
    image_path = sys.argv[1] if len(sys.argv) > 1 else "test.jpg"
    ripe, skipped = analyze(image_path)
    print(f"Report: {ripe} harvestable flower(s), {skipped} bud/undersized.")

    if not ripe:
        print("Decision: WAIT. Not ready yet.")
        return

    print("Decision: HARVEST TIME!")
    arduino = connect_arduino()
    if arduino is None:
        print(">> [Virtual Signal] Cut (Simulation Mode)")
        return
    with arduino:
        arduino.write(b"H")
        arduino.flush()
        print(">> Signal sent to Arduino: CUT ('H')")


if __name__ == "__main__":
    main()
