from ultralytics import YOLO

# model load
model = YOLO("yolov8n.pt")

# training start
model.train(
    data="data.yaml",
    epochs=50,
    imgsz=640
)