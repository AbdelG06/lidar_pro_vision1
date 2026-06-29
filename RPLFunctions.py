import cv2
import numpy as np

def get_camera_objects(frame):

    detector = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    detections = detector.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5
    )

    objects = []

    h, w = frame.shape[:2]

    for (x, y, ww, hh) in detections:

        center_x = x + ww / 2

        radar_x = (center_x - w / 2) * 5

        radar_y = 2000

        objects.append(
            {
                "box": (x, y, ww, hh),
                "radar": (radar_x, radar_y)
            }
        )

    return objects