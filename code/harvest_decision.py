import os
from dotenv import load_dotenv
from roboflow import Roboflow

load_dotenv()

api_key = os.getenv("ROBOFLOW_API_KEY")
if not api_key:
    raise ValueError("Missing ROBOFLOW_API_KEY environment variable.")

# 1. Setup Roboflow model
rf = Roboflow(api_key=api_key)
project = rf.workspace().project("flode")
model = project.version(2).model

# 2. Run inference
print("Analyzing flower image...")
response = model.predict("test.jpg", confidence=50, overlap=30).json()

# 3. Count mature flowers vs. immature buds
flowers_found = 0
buds_found = 0

for prediction in response.get("predictions", []):
    if prediction.get("class") == "flower":
        flowers_found += 1
    elif prediction.get("class") == "bud":
        buds_found += 1

# 4. Make harvest decision
print(f"Report: {flowers_found} bloomed flower(s) and {buds_found} bud(s) detected.")

if flowers_found > 0:
    print("DECISION: HARVEST! (Send signal to motor)")
else:
    print("DECISION: WAIT. (Nothing ready to cut)")
