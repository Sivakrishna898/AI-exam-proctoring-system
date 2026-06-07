from logger import log_event
from ultralytics import YOLO
import cv2

# Load YOLO model
model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    results = model(frame)

    annotated_frame = results[0].plot()

    # Check detected objects
    for result in results:
    for box in result.boxes:

        cls = int(box.cls[0])
        name = model.names[cls]

        if name in ["cell phone", "laptop", "remote", "book"]:

            cv2.putText(
                annotated_frame,
                "SUSPICIOUS OBJECT DETECTED",
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2
            )

            log_event(f"{name} Detected")