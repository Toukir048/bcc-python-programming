"""
Day 08 Classwork - File Handling in Python
Repository style: simple classwork main.py
Topics:
1. File modes
2. Writing files
3. Reading files
4. Append mode
5. Processing text files
6. Searching and counting
7. Basic file operations using os and shutil
"""

import os
import shutil


print("=== Day 08: File Handling Classwork ===")


# ---------------------------------------------------------
# 1. File Modes + with open()
# ---------------------------------------------------------
print("\n--- 1. Creating and Writing a File ---")

with open("students.txt", "w", encoding="utf-8") as file:
    file.write("Ahmed Rahman,85\n")
    file.write("Fatima Begum,92\n")
    file.write("Rahim Uddin,67\n")
    file.write("Nadia Islam,78\n")
    file.write("Karim Sheikh,55\n")

print("students.txt created successfully!")


# ---------------------------------------------------------
# 2. read() - Read the whole file
# ---------------------------------------------------------
print("\n--- 2. Reading Full File using read() ---")

with open("students.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
print("Total characters:", len(content))


# ---------------------------------------------------------
# 3. readline() - Read one line at a time
# ---------------------------------------------------------
print("\n--- 3. Reading Line by Line using readline() ---")

with open("students.txt", "r", encoding="utf-8") as file:
    line1 = file.readline().strip()
    line2 = file.readline().strip()
    line3 = file.readline().strip()

print("Line 1:", line1)
print("Line 2:", line2)
print("Line 3:", line3)


# ---------------------------------------------------------
# 4. readlines() - Read all lines as a list
# ---------------------------------------------------------
print("\n--- 4. Reading All Lines using readlines() ---")

with open("students.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

print(lines)
print("Total lines:", len(lines))
print("First student:", lines[0].strip())
print("Last student:", lines[-1].strip())


# ---------------------------------------------------------
# 5. Best Practice: for loop reading
# ---------------------------------------------------------
print("\n--- 5. Reading File using for loop ---")

with open("students.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())


# ---------------------------------------------------------
# 6. Processing CSV-style text file
# ---------------------------------------------------------
print("\n--- 6. Student Marks Analysis ---")

total_marks = 0
student_count = 0

with open("students.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()

        if line == "":
            continue

        parts = line.split(",")
        name = parts[0]
        marks = int(parts[1])

        total_marks += marks
        student_count += 1

        if marks >= 50:
            status = "Pass"
        else:
            status = "Fail"

        print(f"{name:<20} {marks:>3} marks  [{status}]")

average = total_marks / student_count
print("Class Average:", round(average, 2))
print("Total Students:", student_count)


# ---------------------------------------------------------
# 7. write() with new lines
# ---------------------------------------------------------
print("\n--- 7. Writing Notes File ---")

with open("my_notes.txt", "w", encoding="utf-8") as file:
    file.write("This is my first line.\n")
    file.write("This is my second line.\n")
    file.write("This is my third line.\n")

print("my_notes.txt created successfully!")


# ---------------------------------------------------------
# 8. writelines() with list
# ---------------------------------------------------------
print("\n--- 8. Writing Cities using writelines() ---")

cities = [
    "Dhaka\n",
    "Chittagong\n",
    "Sylhet\n",
    "Rajshahi\n",
    "Khulna\n"
]

with open("cities.txt", "w", encoding="utf-8") as file:
    file.writelines(cities)

print("cities.txt created successfully!")


# ---------------------------------------------------------
# 9. Append Mode
# ---------------------------------------------------------
print("\n--- 9. Append Mode Example ---")

with open("attendance.txt", "w", encoding="utf-8") as file:
    file.write("=== Attendance Register ===\n")
    file.write("Date: 2026-04-27\n")
    file.write("Ahmed Rahman - Present\n")
    file.write("Fatima Begum - Present\n")

with open("attendance.txt", "a", encoding="utf-8") as file:
    file.write("\nDate: 2026-04-28\n")
    file.write("Ahmed Rahman - Absent\n")
    file.write("Fatima Begum - Present\n")

print("Attendance data saved and appended!")

with open("attendance.txt", "r", encoding="utf-8") as file:
    print(file.read())


# ---------------------------------------------------------
# 10. Search inside a file
# ---------------------------------------------------------
print("\n--- 10. Searching Student Name ---")

search_name = "Rahim"
found = False

with open("students.txt", "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        if search_name.lower() in line.lower():
            print(f"Found on line {line_number}: {line.strip()}")
            found = True

if not found:
    print(search_name, "not found!")


# ---------------------------------------------------------
# 11. Count lines, words, and characters
# ---------------------------------------------------------
print("\n--- 11. File Statistics ---")


def file_statistics(filename):
    total_lines = 0
    total_words = 0
    total_characters = 0

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            total_lines += 1
            total_words += len(line.split())
            total_characters += len(line.strip())

    print("File:", filename)
    print("Lines:", total_lines)
    print("Words:", total_words)
    print("Characters:", total_characters)


file_statistics("students.txt")


# ---------------------------------------------------------
# 12. Update file content
# ---------------------------------------------------------
print("\n--- 12. Updating Student Marks ---")


def update_marks(filename, student_name, new_marks):
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()

    updated = False

    for index, line in enumerate(lines):
        if student_name.lower() in line.lower():
            parts = line.strip().split(",")
            old_marks = parts[1]
            lines[index] = f"{parts[0]},{new_marks}\n"
            print(f"Updated {student_name}: {old_marks} to {new_marks}")
            updated = True
            break

    if updated:
        with open(filename, "w", encoding="utf-8") as file:
            file.writelines(lines)
    else:
        print(student_name, "not found!")


update_marks("students.txt", "Rahim Uddin", 75)

print("Updated students.txt:")
with open("students.txt", "r", encoding="utf-8") as file:
    print(file.read())


# ---------------------------------------------------------
# 13. Create result report
# ---------------------------------------------------------
print("\n--- 13. Creating Result Report ---")


def calculate_grade(marks):
    if marks >= 80:
        return "A+"
    elif marks >= 70:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"


def create_result_report(filename):
    students_data = []

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if line == "":
                continue

            name, marks = line.split(",")
            students_data.append((name, int(marks)))

    all_marks = [marks for name, marks in students_data]
    average_marks = sum(all_marks) / len(all_marks)
    highest_marks = max(all_marks)
    lowest_marks = min(all_marks)

    print("=" * 40)
    print("STUDENT RESULT ANALYSIS")
    print("=" * 40)

    for name, marks in students_data:
        grade = calculate_grade(marks)
        print(f"{name:<20} {marks:>3} Grade: {grade}")

    print("-" * 40)
    print("Average:", round(average_marks, 2))
    print("Highest:", highest_marks)
    print("Lowest:", lowest_marks)

    with open("result_report.txt", "w", encoding="utf-8") as file:
        file.write("STUDENT RESULT REPORT\n")
        file.write("=" * 40 + "\n")

        for name, marks in students_data:
            grade = calculate_grade(marks)
            file.write(f"{name},{marks},{grade}\n")

        file.write("-" * 40 + "\n")
        file.write(f"Average: {average_marks:.2f}\n")
        file.write(f"Highest: {highest_marks}\n")
        file.write(f"Lowest: {lowest_marks}\n")

    print("result_report.txt created successfully!")


create_result_report("students.txt")


# ---------------------------------------------------------
# 14. Basic file operations using os module
# ---------------------------------------------------------
print("\n--- 14. Basic File Operations using os ---")

filename = "students.txt"

if os.path.exists(filename):
    print(filename, "exists!")
else:
    print(filename, "does not exist!")

if os.path.isfile(filename):
    print(filename, "is a file.")

print("Current working directory:", os.getcwd())
print("File size:", os.path.getsize(filename), "bytes")

print("\nAll .txt files in current folder:")
for item in os.listdir("."):
    if item.endswith(".txt"):
        print(" -", item)


# ---------------------------------------------------------
# 15. Copy, rename, and delete file safely
# ---------------------------------------------------------
print("\n--- 15. Copy, Rename, and Delete File ---")

if os.path.exists("students.txt"):
    shutil.copy("students.txt", "students_backup.txt")
    print("students_backup.txt created!")

if os.path.exists("students_backup.txt"):
    os.rename("students_backup.txt", "student_records_backup.txt")
    print("Backup file renamed to student_records_backup.txt")

if os.path.exists("student_records_backup.txt"):
    os.remove("student_records_backup.txt")
    print("Temporary backup file deleted!")


# ---------------------------------------------------------
# 16. Working with folders
# ---------------------------------------------------------
print("\n--- 16. Working with Folders ---")

folder_name = "student_data"

if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print(folder_name, "folder created!")
else:
    print(folder_name, "folder already exists!")


# ---------------------------------------------------------
# 17. Safe file reading with try-except
# ---------------------------------------------------------
print("\n--- 17. Safe File Reading ---")


def safe_read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print("ERROR:", filename, "not found!")
        return None
    except PermissionError:
        print("ERROR: No permission to read", filename)
        return None
    except Exception as error:
        print("Unexpected error:", error)
        return None


data = safe_read_file("students.txt")
if data:
    print(data)

missing_data = safe_read_file("missing_file.txt")


# ---------------------------------------------------------
# 18. Mini File Manager Function
# ---------------------------------------------------------
print("\n--- 18. Mini File Manager Demo ---")


def show_text_file_info(filename):
    if os.path.exists(filename) and filename.endswith(".txt"):
        print("File name:", filename)
        print("File size:", os.path.getsize(filename), "bytes")
        print("File content:")

        with open(filename, "r", encoding="utf-8") as file:
            print(file.read())
    else:
        print("File not found or not a text file.")


show_text_file_info("cities.txt")


# ---------------------------------------------------------
# 19. Classwork Activity: City Processing
# ---------------------------------------------------------
print("\n--- 19. City Processing Activity ---")

with open("cities.txt", "r", encoding="utf-8") as file:
    city_lines = file.readlines()

clean_cities = []

for city in city_lines:
    clean_cities.append(city.strip())

print("Total cities:", len(clean_cities))

print("Cities in uppercase:")
for city in clean_cities:
    print(city.upper())

sorted_cities = sorted(clean_cities)

with open("sorted_cities.txt", "w", encoding="utf-8") as file:
    for city in sorted_cities:
        file.write(city + "\n")

print("sorted_cities.txt created successfully!")


# ---------------------------------------------------------
# 20. Assignment Preview: Daily Expense Tracker Starter
# ---------------------------------------------------------
print("\n--- 20. Daily Expense Tracker Starter Example ---")


def add_expense(date, description, amount):
    with open("expenses.txt", "a", encoding="utf-8") as file:
        file.write(f"{date},{description},{amount}\n")
    print("Expense added:", description)


def show_expenses():
    if not os.path.exists("expenses.txt"):
        print("No expenses found.")
        return

    print("All Expenses:")
    with open("expenses.txt", "r", encoding="utf-8") as file:
        for line in file:
            print(line.strip())


def calculate_total_expense():
    if not os.path.exists("expenses.txt"):
        print("Total expense: 0")
        return

    total = 0

    with open("expenses.txt", "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split(",")
            if len(parts) == 3:
                total += float(parts[2])

    print("Total expense:", total)


add_expense("2026-04-27", "Lunch", 150)
add_expense("2026-04-27", "Bus fare", 40)
add_expense("2026-04-27", "Notebook", 80)

show_expenses()
calculate_total_expense()


print("\n=== End of Day 08 Classwork ===")
