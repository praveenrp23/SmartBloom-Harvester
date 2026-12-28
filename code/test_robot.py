import os
from dotenv import load_dotenv
from roboflow import Roboflow

load_dotenv()

api_key = os.getenv("ROBOFLOW_API_KEY")
if not api_key:
    raise ValueError("Missing ROBOFLOW_API_KEY environment variable.")

# 1. Connect to Roboflow YOLOv11 model
rf = Roboflow(api_key=api_key)
project = rf.workspace().project("flode")
model = project.version(2).model

# 2. Run detection and save annotated output
print("Reading 'test.jpg'...")
model.predict("test.jpg").save("prediction.jpg")

print("------------------------------------------------")
print("DONE! Check your folder for 'prediction.jpg'")
print("------------------------------------------------")
