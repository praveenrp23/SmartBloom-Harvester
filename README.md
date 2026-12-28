# FlowD (SmartBloom): AI-Powered Selective Chrysanthemum Flower Harvester (PoC)

A computer-vision and embedded-control Proof of Concept (PoC) for selective chrysanthemum harvesting. The software pipeline uses a custom **YOLOv11** model hosted on Roboflow to distinguish mature blooms from immature buds and sends serial actuation commands to an **Arduino Uno** over USB.

> **Project Status:** Archived as an open-source R&D reference. The vision and serial control pipeline works in simulation mode; physical prototyping was paused due to mechanical fabrication constraints in the end-effector cutter design.

## Problem Statement
Manual harvesting of loose flowers like chrysanthemums in India is labour-intensive and accounts for nearly 40% of production costs. Labour shortages during peak bloom windows lead to delayed harvests and crop wastage.

## System Architecture
The prototype uses a **Master-Slave Architecture**:
* **Host (Brain):** Laptop running Python, OpenCV, and YOLOv11 inference via Roboflow.
* **Controller (Reflex):** Arduino Uno R3 listening over UART (`9600 baud`) via `pyserial`. Receiving `'H'` triggers a 90-degree PWM servo sweep.
* **Proposed End-Effector:** A **Coaxial Vacuum-Shear** concept combining a 5 cm PVC capture chamber, a 12V DC mini vacuum pump, and a sliding guillotine blade driven by an MG996R servo.

## Hardware-Software Co-Design Rule
To stay within the suction limits of a lightweight 12V pump (and match market grading), flowers below a **4 cm diameter threshold** are treated as immature buds in software and skipped until the next harvest cycle.

## Tech Stack
| Layer | Tools / Components |
| :--- | :--- |
| **AI & Vision** | Python 3.9+, YOLOv11 (Roboflow), OpenCV, Ultralytics |
| **Communication** | `pyserial` (UART at 9600 baud) |
| **Microcontroller** | Arduino Uno R3 |
| **Actuation (Planned)** | SG90 (bench test) / MG996R High-Torque Servo, Utility Blade |
| **Pneumatics (Planned)** | 12V DC Mini Vacuum Pump, 5 cm PVC Pipe, Silicone Tubing |

## Repository Structure
```text
flowd-harvester/
├── code/
│   ├── final_system.py          # Main YOLOv11 detection + PySerial ('H') + Simulation Mode
│   ├── harvest_decision.py      # Vision-only decision logic (counts blooms vs. buds)
│   ├── test_robot.py            # Initial Roboflow inference & bounding-box test
│   ├── test_eye.py              # Local YOLOv8n webcam sanity-check script
│   └── Flower_Cutter_Code.ino   # Arduino Uno firmware for servo actuation
├── docs/
│   ├── poc_summary.md           # Executive summary, economics & dual-arm cycle-time math
│   ├── hardware_bom.md          # Coaxial Vacuum-Shear, Prototype & Field BOMs + Wiring
│   └── literature_review.md     # Key findings from floriculture robotics papers
├── images/
│   └── PUT_SCREENSHOTS_HERE.txt # Instructions for adding dataset & output screenshots
├── .env.example                 # Template for ROBOFLOW_API_KEY
├── .gitignore                   # Excludes .env, caches, and temporary test images
├── LICENSE                      # MIT License
├── requirements.txt             # Python dependencies
└── README.md                    # Project overview
```

## Setup & Usage
1. **Clone the repository and install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Configure your Roboflow API key safely:**
   Copy `.env.example` to `.env` and add your key (never commit `.env` to GitHub):
   ```env
   ROBOFLOW_API_KEY=your_roboflow_api_key_here
   ```
3. **Run the main harvester script:**
   Place a sample flower image named `test.jpg` in the repository root (or pass a path) and run:
   ```bash
   python code/final_system.py
   ```
   If no Arduino is connected on `COM3`, the script automatically falls back to **Simulation Mode**.
4. **Upload Arduino firmware (optional hardware test):**
   Open `code/Flower_Cutter_Code.ino` in the Arduino IDE, connect an Arduino Uno R3, and upload.

## Limitations & Why It Stopped Here
* **Cutter Design Bottleneck:** Fabricating a reliable, jam-free sliding guillotine cutter with a V-notch seal inside a 5 cm PVC tube proved impractical with hobby-grade tools and parts. Leaves and petals obstruct the blade track, and maintaining a vacuum seal around a moving blade requires tighter machining tolerances than a student prototype allows.
* **Decision:** Rather than pursuing a patent or startup around an unverified cutting mechanism, this project is open-sourced to document the vision pipeline, dual-arm cycle-time analysis (~9s single-arm vs. ~2-3s pipelined), and mechanical lessons learned.
