import cv2
from ultralytics import YOLO
from logger import log_event

# Face Detection
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# YOLO Model
model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Face Detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        1.3,
        5
    )

    for (x, y, w, h) in faces:

        cv2.rectangle(
            frame,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            2
        )

    if len(faces) > 1:

        cv2.putText(
            frame,
            "MULTIPLE PERSON ALERT",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

        log_event("Multiple Person Detected")

    # YOLO Detection
    results = model(frame)

    for result in results:
        for box in result.boxes:

            cls = int(box.cls[0])
            name = model.names[cls]

            if name in ["cell phone", "laptop", "remote", "book"]:

                cv2.putText(
                    frame,
                    "SUSPICIOUS OBJECT DETECTED",
                    (20, 100),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 0, 255),
                    2
                )

                log_event(f"{name} Detected")

    cv2.imshow(
        "AI Exam Proctoring System",
        frame
    )

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()