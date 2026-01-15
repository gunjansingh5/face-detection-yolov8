from ultralytics import YOLO
import cv2
import sys

# Load YOLO face model
model = YOLO("yolov8n-face.pt")

# Input source
source = "girl.jpg"
if len(sys.argv) > 1:
    source = sys.argv[1]

results = model(source, conf=0.4)

for r in results:
    img = r.plot()
    cv2.imshow("Face Detection", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

