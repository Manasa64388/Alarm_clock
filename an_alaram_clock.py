import datetime
import time

def alaram_clock():
    print("Welcome to the simple program of Alaram Clock in python language.")
    print("Please enter the time you want the alaram to go off.")
    print("Use the 24-hour format (HH:MM). For example, 14:30 for 2:30 PM.")
    while True:
        alaram_time_str = input("Enter alaram time (HH:MM): ")
        try:
            alaram_hr, alaram_min = map(int, alaram_time_str.split(':'))
            now = datetime.datetime.now()
            alaram_time = now.replace(hour = alaram_hr, minute = alaram_min, second = 0, microsecond = 0)
            
            if alaram_time <= now:
                print("The alaram time is in the past. Please enter a future time.")
                continue
            break
        except ValueError:
            print("Invalid format. Please use HH:MM. Try again.")
    print(f"Alaram set for {alaram_time_str}. waiting... ⌛")

    while True:
        current_time = datetime.datetime.now()

        if current_time >= alaram_time:
            print("\n 🔔 ALARAM! ALARAM! ALARAM! 🔔")
            print("It's time to do your work! 💪")
            break
        time.sleep(1)

if __name__ == "__main__":
    alaram_clock()