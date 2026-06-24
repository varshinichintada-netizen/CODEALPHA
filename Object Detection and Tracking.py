from ultralytics import YOLO
import cv2

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

# Open webcam (0) or use video file
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Object Detection + Tracking
    results = model.track(
        frame,
        persist=True,
        conf=0.5
    )

    # Annotated frame
    annotated_frame = results[0].plot()

    cv2.imshow("Object Detection & Tracking", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()