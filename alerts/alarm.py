from playsound import playsound

def play_alarm():
    try:
        playsound("assets/alarm.mp3")
    except Exception as e:
        print("❌ Alarm error:", e)