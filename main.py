from datetime import datetime, timedelta
import time
import pyautogui

now = datetime.now()
midnight = (now + timedelta(days=1)).replace(hour=0,minute=0, second=0, microsecond=0)

while True:
    now = datetime.now()
    diff = (midnight - now).total_seconds()
    if diff <= 0.5:
        break

    time.sleep(0.1)
while True:
    now = datetime.now()
    if now >= midnight:
        where = pyautogui.position()
        pyautogui.click(where)
        print("pressed")
        break
