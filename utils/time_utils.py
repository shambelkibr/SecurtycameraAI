import datetime

def is_night():
    hour = datetime.datetime.now().hour
    return hour >= 10 or hour <= 6