# Hardware Bill of Materials (BOM) & Wiring Guide

## 1. Coaxial Vacuum-Shear End-Effector Concept (Not Fabricated)
| Component | Specification | Purpose |
| :--- | :--- | :--- |
| **Main Chamber** | 2-inch (~5 cm) PVC Pipe, 15 cm length | Protective capture tube for the flower |
| **Vacuum Source** | 12V DC Mini Air/Vacuum Pump | Suction to pull flower head into tube |
| **Pneumatic Line** | Flexible Silicone Tubing | Connects pump to sealed top cap of PVC pipe |
| **Actuator** | MG996R High-Torque Servo Motor | Drives sliding blade across V-notch |
| **Blade** | Standard Utility Knife Blade | Stem cutting edge |
| **Base Plate** | 3 mm Acrylic Sheet or thin Plywood | V-notch stem guide and bottom seal |
| **Power Bridge** | 5V Relay Module | Isolates 5V Arduino logic from 12V pump |

## 2. Tethered Student Prototype (~₹4,500 – ₹5,000)
| Component | Approx. Price (INR) | Notes |
| :--- | :--- | :--- |
| Arduino Uno R3 (with USB cable) | ₹450 – ₹725 | Reflex controller |
| SG90 Micro Servo Motor | ₹100 | Benchtop actuation test |
| Male-to-Male Jumper Wires | ₹100 | Wiring Arduino to servo |
| 4-DOF Acrylic Arm Kit (optional) | ₹1,500 | Basic positioning frame |
| MG996R Servos (x4, optional) | ₹1,200 | Arm joints |
| 4WD Chassis + L298N + Li-Ion Pack | ₹1,450 | Mobility base |

## 3. Standalone Autonomous Field Concept (~₹14,000 – ₹16,000)
| Component | Approx. Price (INR) | Notes |
| :--- | :--- | :--- |
| Raspberry Pi 4 (4GB RAM) | ₹5,500 – ₹6,500 | Onboard YOLO inference |
| RPi Camera Module V2/V3 | ₹2,500 – ₹3,000 | Vision sensor |
| MicroSD Card (64GB Class 10) | ₹400 – ₹600 | OS & weights |
| PCA9685 16-Ch Servo Driver | ₹300 – ₹400 | Multi-servo PWM control |
| 4-DOF Arm + MG996R Servos (x4) | ₹2,700 | Robotic arm |
| 4WD Chassis + L298N + Power | ₹2,500 | Mobility & batteries |

## 4. Basic Benchtop Wiring (Arduino Uno + Servo)
* **Red Wire (Servo VCC)** → **5V Pin** (Arduino)
* **Brown / Black Wire (Servo GND)** → **GND Pin** (Arduino)
* **Orange / Yellow Wire (Servo Signal)** → **Digital Pin 9** (Arduino)

> **Power note:** The Arduino 5V pin is suitable only for a light, no-load SG90 bench test. Power MG996R servos from a separate 5-6 V supply rated for their stall current (allow about 2.5 A per servo), and connect that supply's ground to the Arduino GND.
