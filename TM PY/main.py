"""Time Capsule - Version 2: Capsule class in capsule.py, menu in main.py."""
import capsule as cap


def plural(n):
    return f"{n} day" if n == 1 else f"{n} days"


def get_title(capsules):
    title = ""
    while title == "" or any(c.title.lower() == title.lower() for c in capsules):
        title = input("Enter title: ").strip()
        if title == "":
            print("Title cannot be empty.")
        elif any(c.title.lower() == title.lower() for c in capsules):
            print("That title is already used. Try a different one.")
            title = ""
    return title


def get_message():
    message = ""
    while message == "":
        message = input("Enter message: ").strip()
        if message == "":
            print("Message cannot be empty.")
    return message


def get_unlock_date():
    while True:
        try:
            chosen = cap.parse_date(input("Enter unlock date (DD-MM-YYYY): "))
        except ValueError:
            print("That is not a valid date. Format: DD-MM-YYYY.")
            continue
        if chosen < cap.today():
            print("Past dates are not allowed.")
        else:
            return chosen


def find(capsules, title):
    for item in capsules:
        if item.title.lower() == title.strip().lower():
            return item
    return None


def create(capsules):
    title = get_title(capsules)
    message = get_message()
    unlock = get_unlock_date()
    capsules.append(cap.Capsule(title, message, unlock))
    cap.save_all(capsules)
    print("Capsule sealed.")


def view(capsules):
    if not capsules:
        print("You have no capsules yet.")
        return
    print("-" * 56)
    print(f"{'#':<3}{'Title':<30}{'Unlocks on':<13}Status")
    print("-" * 56)
    for i, item in enumerate(capsules, 1):
        status = "Ready" if item.is_ready() else "Locked"
        print(f"{i:<3}{item.title:<30}{cap.show_date(item.unlock_date):<13}{status}")
    print("-" * 56)


def open_one(capsules):
    item = find(capsules, input("Enter title: "))
    if item is None:
        print("No capsule with that title.")
    elif item.is_ready():
        print(f"\n*** {item.title} (written to be opened on {cap.show_date(item.unlock_date)}) ***")
        print(item.message)
    else:
        print(f"This capsule is locked. Come back in {plural(item.days_left())}.")


def next_up(capsules):
    locked = [c for c in capsules if not c.is_ready()]
    if not locked:
        print("There are no locked capsules.")
        return
    soonest = min(locked, key=lambda c: c.unlock_date)
    print(f"Next capsule: '{soonest.title}' unlocks on {cap.show_date(soonest.unlock_date)} "
          f"- {plural(soonest.days_left())} left.")


def main():
    capsules = cap.load_all()
    running = True
    while running:
        print("\n===== TIME CAPSULE =====")
        print("1. Create a capsule")
        print("2. View all capsules")
        print("3. Open a capsule")
        print("4. Next capsule to unlock")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            create(capsules)
        elif choice == "2":
            view(capsules)
        elif choice == "3":
            open_one(capsules)
        elif choice == "4":
            next_up(capsules)
        elif choice == "5":
            cap.save_all(capsules)
            print("Saved. Goodbye!")
            running = False
        else:
            print("Please enter 1, 2, 3, 4 or 5.")


if __name__ == "__main__":
    main()
