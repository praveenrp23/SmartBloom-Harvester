# FlowD (SmartBloom) — Proof of Concept Summary

## 1. Objective
Automate selective harvesting of loose Chrysanthemum flowers in Indian open fields by distinguishing mature blooms from immature buds using Computer Vision (YOLOv11) and actuating a low-cost robotic cutter via an Arduino Uno.

## 2. Operational Logic (Detect-Decide-Act)
1. **Image Acquisition:** Load a test image (live webcam capture not yet integrated).
2. **AI Inference:** Run custom-trained YOLOv11 model (`flode` v2 on Roboflow).
3. **Classification:** Separate detections into `flower` (mature bloom) and `bud` (immature).
4. **Threshold Check:** Trigger harvest only when `class == "flower"`, confidence > 50% and, if calibrated, diameter ≥ 4 cm.
5. **Actuation:** Send `'H'` over USB Serial (`9600 baud`) to Arduino Uno; fall back to Simulation Mode if hardware is absent.

## 3. Hardware-Software Co-Design Rule
To keep pneumatic requirements lightweight and affordable:
* Clearance tube sizing: $D_{tube} = D_{max} + C$ (e.g., 7 cm max flower diameter + 1.5 cm clearance ≈ 8.5 cm). The 5 cm tube is for benchtop tests only, with flower heads small enough to fit it; full-size blooms need the wider tube.
* Any flower below **4 cm diameter** (where a compact 12V vacuum pump struggles to generate sufficient lift) is classified as a **bud** in software and left on the plant to mature for the next cycle. The software applies this only when `PIXELS_PER_CM` is calibrated.

## 4. Dual-Arm Cycle-Time Analysis (Theoretical)
* **Single-Arm Sequential Cycle (~9 sec/flower):** Move to flower (1s) → Cut (1s) → Travel to basket (3s) → Drop (1s) → Return to plant (3s). Roughly 70% of cycle time is spent travelling.
* **Asynchronous Dual-Arm / Coaxial Vacuum-Shear (~2–3 sec/flower):** Decoupling cutting from transport allows continuous snipping while vacuum suction transports severed blooms directly to a collection basket.

## 5. Estimated Economic Comparison
*Design targets and rough estimates, not measured results.*

| Metric | Manual Labour | Proposed Robot (Target) |
| :--- | :--- | :--- |
| **Daily Operating Cost** | ₹500 – ₹800 / person | ~₹20 (electricity) |
| **Availability** | Seasonal shortages | 24/7 (target) |
| **Consistency** | Fatigue after ~4 hours | Continuous (target) |
| **Target Unit Cost** | N/A | ₹8,000 – ₹12,000 (goal; current BOM estimate ₹14,000 – ₹16,000) |

## 6. Mechanical Bottleneck & Archive Note
While the software pipeline and serial command logic are implemented, fabricating a jam-free sliding guillotine cutter with a reliable V-notch vacuum seal inside a PVC capture tube proved impractical with hobby-grade parts and tooling. Project development is archived here as an open-source R&D reference.
