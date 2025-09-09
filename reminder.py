import time

class Reminder:
    def __init__(self, name, dosage, time_str):
        self.name = name
        self.dosage = dosage
        self.time_str = time_str  # format HH:MM

def start_reminder_service(reminders):
    if not reminders:
        print("No reminders to start.")
        return

    print("⏳ Reminder service started... (Press Ctrl+C to stop)")
    try:
        while True:
            now = time.strftime("%H:%M")
            for r in reminders:
                if now == r.time_str:
                    print(f"🔔 Reminder: Take {r.dosage} of {r.name}")
                    time.sleep(60)  # avoid repeating immediately
            time.sleep(10)
    except KeyboardInterrupt:
        print("\nReminder service stopped.")
