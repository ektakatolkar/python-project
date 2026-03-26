import datetime
import time

# Take input in 12-hour format
alarm_input = input("Enter alarm time (HH MM AM/PM): ").upper()

# Split input
alarm_hour, alarm_minute, period = alarm_input.split()

alarm_hour = int(alarm_hour)
alarm_minute = int(alarm_minute)

# Convert to 24-hour format
if period == "PM" and alarm_hour != 12:
    alarm_hour += 12
elif period == "AM" and alarm_hour == 12:
    alarm_hour = 0

print("Alarm is set successfully!")

while True:
    now = datetime.datetime.now()
    
    current_hour = now.hour
    current_minute = now.minute

    print("Current time:", now.strftime("%I:%M:%S %p"))

    if current_hour == alarm_hour and current_minute == alarm_minute:
        print("⏰ Alarm Ringing !! Wake Up!")

        # Snooze loop
        while True:
            choice = input("Type 'snooze' or 'stop': ").lower()

            if choice == "snooze":
                snooze_min = int(input("Enter snooze time in minutes: "))
                
                # Add snooze time
                snooze_time = now + datetime.timedelta(minutes=snooze_min)
                alarm_hour = snooze_time.hour
                alarm_minute = snooze_time.minute
                
                print(f"Snoozed! Next alarm at {snooze_time.strftime('%I:%M %p')}")
                break

            elif choice == "stop":
                print("Alarm stopped.")
                exit()

            else:
                print("Invalid input. Try again.")

    time.sleep(1)