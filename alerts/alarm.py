# from playsound import playsound

# def play_alarm():
#     try:
#         playsound("assets/alarm.mp3")
#     except Exception as e:
#         print("❌ Alarm error:", e)


import os

def play_alarm():
    os.system("cvlc --play-and-exit assets/alarm.mp3 > /dev/null 2>&1")