students = [
    ["Rahim Uddin", 101, ["P", "P", "A", "P", "L", "P", "P"]],
    ["Karim Hasan", 102, ["P", "A", "A", "P", "L", "A", "P"]],
    ["Nadia Islam", 103, ["P", "P", "P", "P", "P", "L", "P"]],
    ["Fatima Begum", 104, ["A", "P", "L", "P", "A", "P", "L"]],
    ["Ahmed Rahman", 105, ["P", "P", "P", "A", "P", "P", "L"]],
]

report = [
    [
        name,
        roll,
        attendance,
        attendance.count("P"),
        attendance.count("A"),
        attendance.count("L"),
        ((attendance.count("P") + attendance.count("L") * 0.5) / len(attendance)) * 100
    ]
    for name, roll, attendance in students
]

sorted_report = sorted(report, key=lambda student: student[6], reverse=True)

print("=" * 75)
print(f"{'CLASS ATTENDANCE REPORT':^75}")
print("=" * 75)
print(f"{'Roll':<8}{'Name':<20}{'P':<6}{'A':<6}{'L':<6}{'Percentage':<15}{'Status'}")
print("-" * 75)

for name, roll, attendance, present, absent, late, percentage in sorted_report:
    status = "Good" if percentage >= 75 else "Warning"
    print(f"{roll:<8}{name:<20}{present:<6}{absent:<6}{late:<6}{percentage:<15.2f}{status}")

print("=" * 75)

warning_students = [
    [name, roll, percentage]
    for name, roll, attendance, present, absent, late, percentage in sorted_report
    if percentage < 75
]

print("\nWARNING LIST: Students below 75% attendance")
print("-" * 50)

if warning_students:
    for name, roll, percentage in warning_students:
        print(f"Roll {roll} - {name}: {percentage:.2f}%")
else:
    print("No students below 75% attendance.")