# Train the Model on Custom Dataset using YOLOv8

## 📌 Project Overview

This project demonstrates how to train an object detection model using the Ultralytics YOLOv8 architecture on a custom dataset. The dataset is structured into training and validation subsets containing images and corresponding annotation labels.

---

## 📁 Project Structure

```
C:.
├── dataset/
│   ├── images/
│   │   ├── train/
│   │   └── val/
│   └── labels/
│       ├── train/
│       └── val/
├── dataset 2/
│   ├── images/
│   │   ├── train/
│   │   └── val/
│   └── labels/
│       ├── train/
│       └── val/
└── runs/
    └── detect/
        ├── train*/
            └── weights/
```

---

## ⚙️ Requirements

* Python ≥ 3.8
* Install dependencies:

```
pip install ultralytics
```

---

## 📊 Dataset Format

* Images: `.jpg` / `.png`
* Labels: YOLO format (`.txt`)

Each label file contains:

```
<class_id> <x_center> <y_center> <width> <height>
```

---

## 🧠 Model Training

### Basic Training

```
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

model.train(
    data="data.yaml",
    epochs=50,
    imgsz=640
)
```

### Training with Batch Size

```
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

model.train(
    data="data.yaml",
    epochs=50,
    imgsz=640,
    batch=8
)
```

---

## 📄 data.yaml Example

```
train: dataset/images/train
val: dataset/images/val

nc: 1
names: ["object"]
```

---

## 📈 Output

Training results are stored in:

```
runs/detect/train*/
```

Each run contains:

* `weights/best.pt` → Best model
* `weights/last.pt` → Last epoch model
* Training metrics and plots

---

## 🚀 How to Run

1. Open VS Code terminal
2. Navigate to project folder
3. Execute:

```
python train.py
```

---

## 📌 Notes

* Multiple runs are automatically saved (`train`, `train2`, etc.)
* Use `best.pt` for inference
* Modify `data.yaml` to switch datasets

---

## 📎 Future Improvements

* Hyperparameter tuning
* Model comparison (YOLOv8 variants)
* Deployment using APIs
