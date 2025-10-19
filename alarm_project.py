import datetime
import time
import random
from playsound import playsound  

# Random alarm messages
messages = [
    "Wake up!",
    "Time to start your day!",
    "Don't sleep more!",
    "Alarm ringing!"
]

# Ask user to set alarm time
alarm_time_str = input("Set alarm time (HH:MM:SS AM/PM format): ")

# Convert the input string into a time object
try:
    alarm_time = datetime.datetime.strptime(alarm_time_str, "%I:%M:%S %p").time()
except ValueError:
    print("Invalid time format! Use HH:MM:SS AM/PM (e.g., 07:30:00 AM)")
    exit()

print(f"Alarm set for {alarm_time.strftime('%I:%M:%S %p')}...")

# Check the time continuously
while True:
    now = datetime.datetime.now().time().replace(microsecond=0)
    if now == alarm_time:
        print(random.choice(messages))
        playsound(r"C:\Users\KAVYA JAMMALAMUDI\Downloads\Alarm_sound\alarm-327234.mp3")
        break
    time.sleep(1)
