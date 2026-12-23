import cv2
import csv
import os
import numpy as np

from datetime import datetime
from ultralytics import YOLO

model = YOLO("yolo11n.pt")

CAMERA_SOURCE = [0,1]

os.makedirs("intrusion_evidence", exist_ok=True)

log_file = "intrusion_event.csv"

if not os.path.exists(log_file):
    with open(log_file, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Date",
            "Time",
            "Camera",
            "Event"
        ])

camera = []

for camera_id, source in enumerate(CAMERA_SOURCE):
    cap = cv2.VideoCapture(source)

    if cap.isOpened():
        camera.append((camera_id, cap))
        print(f"Camera {camera_id + 1} connected")
    else:
        print(f"Camera {camera_id + 1} unavailable")
if not camera:
    print("ERROR: NO Camera Found!")
    exit()
previous_intrusion = {}

print("Multi_camera Security System Started")
print("Press q to exit")

while True:
    for camera_id , cap in camera:
        ret, frame = cap.read()

        if not ret:
            continue

        height, wigeth = frame.shape[:2]

        zone = np.array([
            [int(wigeth * 0.35), int(height * 0.25)],
            [int(wigeth * 0.90), int(height * 0.25)],
            [int(wigeth * 0.90), int(height * 0.90)],
            [int(wigeth * 0.35), int(height * 0.90)]

        ], dtype=np.int32)

        cv2.polylines(
            frame,
            [zone],
            True,
            (0,255,255),
            3
        )

        cv2.putText(
            frame,
            "RESTRICTED AREA",
            (zone[0][0], zone[0][1] - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0,255,255),
            2
        )

        results = model.predict(
            frame,
            classes=[0],
            conf=0.45,
            imgsz=416,
            verbose=False
        )

        intrusion_id = 0

        for box in results[0].boxes:
            x1, y1, x2, y2 = map(
                int, box.xyxy[0].tolist()
            )

            center_x = (x1 + x2) // 2
            foot_y = y2

            inside = cv2.pointPolygonTest(
                zone,
                (center_x, foot_y),
                False
            ) >= 0

            if inside:
                intrusion_id += 1
                color = (0,0,255)
                label = "INTRUDER"
            else:
                color = (0,255, 0)
                label = "PERSON"
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                2
            )
            cv2.putText(
                frame,
                label,
                (x1, y1 -10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                color,
                2
            )

    if intrusion_id > 0:
        status = "INTRUSION ALERT!"
        alert_color = (0,0,255)

        if not previous_intrusion.get(camera_id, False):
            now  = datetime.now()

            tiemstemp = now.strftime("%Y%m%d_%H%M%S")
            image_paht = (
                f"intrusion_evidence/"
                f"camera{camera_id + 1}_{tiemstemp}.jpg"
            )

            cv2.imwrite(image_paht, frame)

            with open(log_file, "a" ,newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                        now.strftime("%Y-%m-%d"),
                        now.strftime("%H:%M:%S"),
                        "preson Detected",
                        intrusion_id
                    ])
                print(f"ALERT! Intrusion detected"
                      f"on Camera { camera_id + 1}")
        else:
                status = "AREA SECURE"
                color = (0,255,0)
        previous_detection = intrusion_id > 0

        cv2.putText(
            frame,
            f"CAMERA {camera_id + 1}",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255,255,255),
            2
        )

        cv2.putText(
            frame,
            status,
            (20, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255,255,255),
            2
        )
        cv2.putText(
            frame,
            f"Intruders: {intrusion_id}",
            (20, 110),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255,255,255),
            2
        )

        cv2.imshow(f"Security Camera {camera_id + 1}",
                   frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
                break
for camera_id, cap in camera:
    cap.release()
cv2.destroyAllWindows()
print("System stopped")
