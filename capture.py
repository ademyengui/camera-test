import cv2
import time
import os
from datetime import datetime

RTSP_URL = "rtsp://admin:HQZEIK@192.168.1.13:554/h264/ch01/main/av_stream"
CAMERA_ID = "cam_01"
FRAME_INTERVAL = 1  # seconds
OUTPUT_DIR = os.path.expanduser("~/pollution_frames")  # explicit, always clear

os.makedirs(OUTPUT_DIR, exist_ok=True)
print(f"Saving frames to: {OUTPUT_DIR}")

cap = cv2.VideoCapture(RTSP_URL, cv2.CAP_FFMPEG)

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Stream lost — reconnecting...")
            cap.release()
            time.sleep(2)
            cap = cv2.VideoCapture(RTSP_URL, cv2.CAP_FFMPEG)
            continue

        timestamp = datetime.utcnow().strftime("%Y%m%dT%H%M%S")
        filename = os.path.join(OUTPUT_DIR, f"{CAMERA_ID}_{timestamp}.jpg")
        cv2.imwrite(filename, frame)
        print(f"[{timestamp}] Saved: {filename}")

        time.sleep(FRAME_INTERVAL)

except KeyboardInterrupt:
    print("\nStopped.")
finally:
    cap.release()