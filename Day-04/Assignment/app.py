while True:
    days = int(input("Enter number of days: "))
    periods = int(input("Enter number of periods per day: "))

    subjects = []

    print("\nEnter subject names.")
    print("Type 'stop' if you want to enter fewer subjects.\n")

    total_slots = days * periods

    for i in range(total_slots):
        subject = input(f"Enter subject for slot {i + 1}: ")

        if subject.lower() == "stop":
            break

        subjects.append(subject)

    if len(subjects) == 0:
        print("No subjects entered. Please try again.")
        continue

    print("\n" + "=" * 70)
    print(f"{'WEEKLY TIMETABLE':^70}")
    print("=" * 70)

    index = 0

    for day in range(1, days + 1):
        print(f"\nDay {day}")
        print("-" * 70)

        for period in range(1, periods + 1):
            subject = subjects[index % len(subjects)]
            print(f"Day {day} Period {period:<2}: {subject}")
            index += 1

    print("=" * 70)

    choice = input("\nDo you want to generate another timetable? (yes/no): ")

    if choice.lower() != "yes":
        print("Program exited.")
        break