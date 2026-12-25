"""Usage: python detect.py video.mp4 calibration.json"""
import csv, json, sys
from collections import defaultdict, deque
from itertools import combinations
import cv2
import numpy as np
from ultralytics import YOLO
from scoring import ttc, risk_level

CLASSES = {0: "person", 1: "bicycle", 2: "car", 3: "motorcycle", 5: "bus", 7: "truck"}

def main(video, calib_file):
    with open(calib_file) as f:
        calib = json.load(f)
    H, _ = cv2.findHomography(np.float32(calib["image_points"]), np.float32(calib["road_points_m"]))
    cap = cv2.VideoCapture(video)
    if not cap.isOpened():
        sys.exit(f"Cannot open {video}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    model = YOLO("yolov8n.pt")
    history = defaultdict(lambda: deque(maxlen=10))
    last_logged, events, frame_no = {}, [], 0
    out = None
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        frame_no += 1
        now = frame_no / fps
        result = model.track(frame, persist=True, classes=list(CLASSES), verbose=False)[0]
        users = {}
        if result.boxes.id is not None:
            for box, tid, cls in zip(result.boxes.xyxy.tolist(), result.boxes.id.int().tolist(), result.boxes.cls.int().tolist()):
                foot = np.float32([[[(box[0] + box[2]) / 2, box[3]]]])
                pos = cv2.perspectiveTransform(foot, H)[0][0]
                h = history[tid]
                h.append((now, float(pos[0]), float(pos[1])))
                if len(h) >= 5:
                    dt = h[-1][0] - h[0][0]
                    vel = ((h[-1][1] - h[0][1]) / dt, (h[-1][2] - h[0][2]) / dt)
                    users[tid] = (h[-1][1:], vel, CLASSES[cls])
        for (i, a), (j, b) in combinations(users.items(), 2):
            if a[2] == b[2] == "person":
                continue
            t = ttc(a[0], a[1], b[0], b[1])
            level = risk_level(t)
            key = tuple(sorted((i, j)))
            if level in ("High", "Critical") and now - last_logged.get(key, -99) > 3:
                last_logged[key] = now
                events.append([round(now, 2), a[2], b[2], round(t, 2), level])
        image = result.plot()
        if out is None:
            size = (image.shape[1], image.shape[0])
            out = cv2.VideoWriter("output.mp4", cv2.VideoWriter_fourcc(*"mp4v"), fps, size)
        out.write(image)
    cap.release()
    if out:
        out.release()
    with open("events.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["time_s", "user_1", "user_2", "ttc_s", "risk"])
        w.writerows(events)
    print(f"{len(events)} events saved to events.csv")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
