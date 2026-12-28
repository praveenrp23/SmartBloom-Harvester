# SmartBloom Harvester (FlowD): AI-Powered Selective Chrysanthemum Flower Harvester (PoC)

A computer-vision and embedded-control Proof of Concept (PoC) for selective chrysanthemum harvesting. The software pipeline uses a custom **YOLOv11** model hosted on Roboflow to distinguish mature blooms from immature buds and sends serial actuation commands to an **Arduino Uno** over USB.

> **Project Status:** Archived as an open-source R&D reference. The vision and serial control pipeline works in simulation mode; physical prototyping was paused due to mechanical fabrication constraints in the end-effector cutter design.

## Problem Statement
Manual harvesting of loose flowers like chrysanthemums in India is labour-intensive and is a major part of production costs. Labour shortages during peak bloom windows lead to delayed harvests and crop wastage.

## System Architecture
The prototype uses a **Master-Slave Architecture**:
* **Host (Brain):** Laptop running Python, OpenCV, and YOLOv11 inference via Roboflow.
* **Controller (Reflex):** Arduino Uno R3 listening over UART (`9600 baud`) via `pyserial`. Receiving `'H'` triggers a 90-degree PWM servo sweep.
* **Proposed End-Effector:** A **Coaxial Vacuum-Shear** concept combining a 5 cm PVC capture chamber, a 12V DC mini vacuum pump, and a sliding guillotine blade driven by an MG996R servo.

## Hardware-Software Co-Design Rule
To stay within the suction limits of a lightweight 12V pump (and match market grading), flowers below a **4 cm diameter threshold** are skipped until the next harvest cycle. The check uses bounding-box size, so it needs `PIXELS_PER_CM` calibrated at a fixed camera distance; without it, only the model's `flower`/`bud` labels are used.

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
SmartBloom-Harvester/
├── code/
│   ├── final_system.py          # Detection + serial command ('H') + simulation mode
│   ├── harvest_decision.py      # Decision logic, including the size threshold
│   ├── test_robot.py            # Roboflow inference and bounding-box test
│   ├── test_eye.py              # Local YOLOv8n webcam sanity check
│   └── Flower_Cutter_Code.ino   # Arduino firmware for servo actuation
├── docs/
│   ├── poc_summary.md
│   ├── hardware_bom.md
│   └── literature_review.md
├── images/
│   ├── prediction.png
│   └── roboflow_dataset.png
├── .gitignore
├── LICENSE
├── requirements.txt
└── README.md
```

## Results
**Model:** YOLOv11 object detection (Fast), `flowd/2` on Roboflow
**Dataset:** 42 images, 2 classes (`flower`, `bud`)

| Metric (validation set) | Value |
| :--- | :--- |
| mAP@50 | 64.8% |
| Precision | 65.2% |
| Recall | 66.9% |
| F1 | 66.1% |

| Class | AP@50 (validation set) |
| :--- | :--- |
| flower | 78.0% |
| bud | 51.0% |

*Small dataset, so treat these as early PoC results. Bud detection is the weaker class; more labelled bud images are the next step.*

![Sample prediction](images/prediction.png)
![Roboflow dataset](images/roboflow_dataset.png)

## Setup & Usage
1. **Clone the repository and install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Configure your Roboflow API key safely:**
   Add your key to a `.env` file:
   ```env
   ROBOFLOW_API_KEY=your_roboflow_api_key_here
   ARDUINO_PORT=COM3
   # Optional: enables the 4 cm check. Photograph a ruler at the working distance.
   # PIXELS_PER_CM=<pixels spanned by 1 cm>
   ```
3. **Run the main harvester script:**
   Pass an image path (default: `test.jpg` in the current folder):
   ```bash
   python code/final_system.py path/to/flower.jpg
   ```
   If no Arduino is connected on `COM3`, the script automatically falls back to **Simulation Mode**.
4. **Upload Arduino firmware (optional hardware test):**
   Open `code/Flower_Cutter_Code.ino` in the Arduino IDE, connect an Arduino Uno R3, and upload.

## Limitations & Why It Stopped Here
* **Cutter Design Bottleneck:** Fabricating a reliable, jam-free sliding guillotine cutter with a V-notch seal inside a 5 cm PVC tube proved impractical with hobby-grade tools and parts. Leaves and petals obstruct the blade track, and maintaining a vacuum seal around a moving blade requires tighter machining tolerances than a student prototype allows.
* **Decision:** Rather than pursuing a patent or startup around an unverified cutting mechanism, this project is open-sourced to document the vision pipeline, dual-arm cycle-time analysis (theoretical: ~9 s single-arm vs. ~2-3 s pipelined), and mechanical lessons learned.
