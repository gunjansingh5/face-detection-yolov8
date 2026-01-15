# Face Detection Project (YOLOv8)
This project performs face detection on images using a pre-trained YOLOv8 model and OpenCV in Python.

## Description
The objective of this project is to detect human faces in an input image and display bounding boxes around the detected faces with confidence scores.

## Technologies Used
Python
YOLOv8 (Ultralytics)
OpenCV
NumPy

## How to Run the Project
1. Install the required libraries:
pip install -r requirements.txt

2. Run the face detection script:
python detect.py girl.jpg

## Output
After running the script, the detected image with face bounding boxes is generated and displayed.  
The output image is also saved automatically inside the `runs/detect` folder.

## Note
This project uses a pre-trained YOLOv8 face detection model and focuses on implementation and inference rather than model training.
