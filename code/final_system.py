import os
import time
import serial
from dotenv import load_dotenv
from roboflow import Roboflow

# Load environment variables from .env file (if present)
load_dotenv()

# --- SECTION 1: HARDWARE SETUP (The Body) ---
# Change 'COM3' to match your Arduino's port in Device Manager / Arduino IDE.
SERIAL_PORT = os.getenv("ARDUINO_PORT", "COM3")
BAUD_RATE = 9600

arduino = None
try:
    arduino = serial.Serial(port=SERIAL_PORT, baudrate=BAUD_RATE, timeout=0.1)
    time.sleep(2)  # Wait for Arduino reset after serial connection
    print(f"[OK] Arduino connected on {SERIAL_PORT}!")
except Exception:
    print(f"[INFO] No Arduino found on {SERIAL_PORT}. Running in SIMULATION MODE.")

# --- SECTION 2: AI SETUP (The Brain) ---
api_key = os.getenv("ROBOFLOW_API_KEY")
if not api_key:
    raise ValueError(
        "Missing ROBOFLOW_API_KEY! Add it to a .env file or set it in your terminal:\n"
        "  Windows (PowerShell): $env:ROBOFLOW_API_KEY='your_key_here'\n"
        "  Windows (CMD):        set ROBOFLOW_API_KEY=your_key_here\n"
        "  Linux/Mac:            export ROBOFLOW_API_KEY=your_key_here"
    )

rf = Roboflow(api_key=api_key)
project = rf.workspace().project("flode")
model = project.version(2).model

# --- SECTION 3: THE HARVEST LOOP ---
IMAGE_PATH = "test.jpg"
print(f"\nRobot is watching for flowers using '{IMAGE_PATH}'...\n")

response = model.predict(IMAGE_PATH, confidence=50, overlap=30).json()

flowers = 0
buds = 0
for prediction in response.get("predictions", []):
    label = prediction.get("class")
    if label == "flower":
        flowers += 1
    elif label == "bud":
        buds += 1

print(f"Report: Found {flowers} bloomed flower(s) and {buds} immature bud(s).")

# --- SECTION 4: THE DECISION ---
if flowers > 0:
    print("Decision: HARVEST TIME!")
    if arduino:
        arduino.write(bytes("H", "utf-8"))
        print(">> Signal sent to Arduino: CUT ('H')")
    else:
        print(">> [Virtual Signal] Motor cuts the stem! (Simulation Mode)")
else:
    print("Decision: WAIT. Not ready yet.")

print("\n--------------------------------")
if arduino:
    arduino.close()
