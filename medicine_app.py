from database import load_reminders, save_reminder
from reminder import start_reminder_service, Reminder

# Load saved reminders from DB
reminders = load_reminders()

def add_reminder():
    name = input("Enter medicine name: ")
    dosage = input("Enter dosage: ")
    time_str = input("Enter time (HH:MM): ")
    reminder = Reminder(name, dosage, time_str)
    reminders.append(reminder)
    save_reminder(reminder)
    print(f"✅ Reminder for {name} at {time_str} added!")

def view_reminders():
    if not reminders:
        print("No reminders yet.")
        return
    for i, r in enumerate(reminders, 1):
        print(f"{i}. {r.name} - {r.dosage} at {r.time_str}")

def main():
    while True:
        print("\n--- Medicine Reminder App ---")
        print("1. Add Reminder")
        print("2. View Reminders")
        print("3. Start Reminder Service")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_reminder()
        elif choice == "2":
            view_reminders()
        elif choice == "3":
            start_reminder_service(reminders)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
