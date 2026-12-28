from ultralytics import YOLO

# 1. Load pre-trained YOLOv8 Nano model for webcam sanity check
model = YOLO("yolov8n.pt")

# 2. Run live inference on default webcam (source=0)
model.predict(source="0", show=True)
