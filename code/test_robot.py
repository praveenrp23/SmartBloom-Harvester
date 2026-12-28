"""Run inference and save an annotated image. Run: python code/test_robot.py [image]"""
import os
import sys

from dotenv import load_dotenv
from roboflow import Roboflow

load_dotenv()

api_key = os.getenv("ROBOFLOW_API_KEY")
if not api_key:
    raise ValueError("Missing ROBOFLOW_API_KEY environment variable.")

image_path = sys.argv[1] if len(sys.argv) > 1 else "test.jpg"

model = Roboflow(api_key=api_key).workspace().project("flowd").version(2).model

print(f"Reading '{image_path}'...")
model.predict(image_path, confidence=50, overlap=30).save("prediction.jpg")
print("DONE! Check your folder for 'prediction.jpg'")
