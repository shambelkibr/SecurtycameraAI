import os
import time
import cv2

def ensure_folder(path):
    os.makedirs(path, exist_ok=True)

def save_image(frame, path):
    filename = os.path.join(path, f"intruder_{int(time.time())}.jpg")
    cv2.imwrite(filename, frame)
    return filename