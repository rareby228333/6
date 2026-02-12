from ultralytics import YOLO

model = YOLO("yolov8n.pt")

results = model("image.png")

for r in results:
    for box in r.boxes:
        cls_id = int(box.cls[0])
        name = model.names[cls_id]
        conf = float(box.conf[0])
        print(name, round(conf * 100, 2), "%")
