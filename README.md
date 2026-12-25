# RoadGuard (starter prototype)

Detects and tracks road users in a fixed-camera video, estimates Time-to-Collision and logs High and Critical events.

## Run
    pip install -r requirements.txt
    python test_scoring.py
    python detect.py video.mp4 calibration.json
    streamlit run app.py

## Calibrate first
Replace the sample values in calibration.json with four points on the road in your video (pixels) and their measured positions in metres. Results are meaningless without this.

## Not yet built
PET, braking/swerving detection, heatmap, live warnings, risk prediction and emergency modules.
No accuracy has been measured. The first run downloads the YOLO model weights.
Check the Ultralytics licence (AGPL-3.0) before reusing this code.
