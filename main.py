import time
from camera.camera import Camera
from detection.detector import PersonDetector
from utils.file_handler import ensure_folder, save_image
from alerts.email_alert import send_email
from alerts.telegram_alert import send_telegram
from alerts.alarm import play_alarm
import config

def main():
    cam = Camera()
    detector = PersonDetector()

    ensure_folder(config.SAVE_PATH)

    last_trigger = 0

    while True:
        ret, frame = cam.get_frame()
        if not ret:
            print("❌ Camera error")
            break

        detected = detector.detect(frame, config.CONFIDENCE_THRESHOLD)

        current_time = time.time()

        if detected and (current_time - last_trigger > config.COOLDOWN):
            print("🚨 ALERT: Person detected!")

            image_path = save_image(frame, config.SAVE_PATH)

            send_email(image_path)
            send_telegram(image_path)
            play_alarm()

            last_trigger = current_time

    cam.release()

if __name__ == "__main__":
    main()