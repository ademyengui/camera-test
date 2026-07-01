import cv2
import time

RTSP_URL = "rtsp://admin:HQZEIK@192.168.1.13:554/h264/ch01/main/av_stream"

cap = cv2.VideoCapture(RTSP_URL, cv2.CAP_FFMPEG)

if not cap.isOpened():
    print("Failed to connect")
    exit()

print("Connected — capturing test frame...")
ret, frame = cap.read()

if ret:
    cv2.imwrite("test_frame.jpg", frame)
    print(f"Frame saved: {frame.shape}")  # should print (1080, 1920, 3)
else:
    print("Connected but failed to grab frame")

cap.release()