"""Detection + harvest decision logic. Run: python code/harvest_decision.py [image]"""
import os
import sys

from dotenv import load_dotenv

MIN_DIAMETER_CM = 4.0


def get_pixels_per_cm():
    """Calibration value from .env. Valid only for a fixed camera-to-flower distance."""
    value = os.getenv("PIXELS_PER_CM")
    if not value:
        return None
    ppc = float(value)
    if ppc <= 0:
        raise ValueError("PIXELS_PER_CM must be greater than 0.")
    return ppc


def classify(predictions, pixels_per_cm=None):
    """Return (ripe, skipped). A 'flower' under MIN_DIAMETER_CM is skipped."""
    ripe = skipped = 0
    for p in predictions:
        label = p.get("class")
        if label == "bud":
            skipped += 1
        elif label == "flower":
            if pixels_per_cm and max(p["width"], p["height"]) / pixels_per_cm < MIN_DIAMETER_CM:
                skipped += 1
            else:
                ripe += 1
    return ripe, skipped


def analyze(image_path):
    """Run the Roboflow model on one image and return (ripe, skipped)."""
    load_dotenv()
    api_key = os.getenv("ROBOFLOW_API_KEY")
    if not api_key:
        raise ValueError("Missing ROBOFLOW_API_KEY. Add it to a .env file or set it in your terminal.")
    if not os.path.isfile(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    ppc = get_pixels_per_cm()
    if ppc is None:
        print("[WARN] PIXELS_PER_CM not set: size check is OFF, using model labels only.")

    from roboflow import Roboflow

    model = Roboflow(api_key=api_key).workspace().project("flowd").version(2).model
    response = model.predict(image_path, confidence=50, overlap=30).json()
    return classify(response.get("predictions", []), ppc)


if __name__ == "__main__":
    ripe, skipped = analyze(sys.argv[1] if len(sys.argv) > 1 else "test.jpg")
    print(f"Report: {ripe} harvestable flower(s), {skipped} bud/undersized.")
    print("DECISION: HARVEST!" if ripe else "DECISION: WAIT.")
