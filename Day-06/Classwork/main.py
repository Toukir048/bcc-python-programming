print("=== Session 6: Tuple, Set, Dictionary ===")

# Tuple
student = ("Ahmed", 22, "CSE", 3.75)
print(student)
print(student[0])
print(student[-1])

name, age, dept, cgpa = student
print(name)
print(age)
print(dept)
print(cgpa)

numbers = (3, 1, 4, 1, 5, 9)
print(numbers.count(1))
print(numbers.index(5))
print(len(numbers))
print(min(numbers))
print(max(numbers))
print(sum(numbers))


# Set
fruits = {"mango", "banana", "apple", "mango"}
print(fruits)

fruits.add("orange")
print(fruits)

fruits.update(["litchi", "guava"])
print(fruits)

fruits.discard("banana")
print(fruits)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)
print(a & b)
print(a - b)
print(a ^ b)

attendance = ["Ahmed", "Fatima", "Ahmed", "Rahim", "Fatima"]
unique_attendance = set(attendance)
print(unique_attendance)


# Dictionary
student_info = {
    "name": "Ahmed",
    "age": 22,
    "dept": "CSE",
    "cgpa": 3.75
}

print(student_info)
print(student_info["name"])
print(student_info.get("city", "Not found"))

student_info["city"] = "Dhaka"
student_info["cgpa"] = 3.80
print(student_info)

student_info.update({"email": "ahmed@gmail.com", "active": True})
print(student_info)

print(student_info.keys())
print(student_info.values())
print(student_info.items())

for key, value in student_info.items():
    print(key, ":", value)

marks = {
    "Math": 85,
    "English": 92,
    "Physics": 78
}

for subject, mark in marks.items():
    print(subject, mark)

average = sum(marks.values()) / len(marks)
print("Average:", average)

contacts = {
    "Ahmed": "01711234567",
    "Fatima": "01811234567",
    "Rahim": "01911234567"
}

print(contacts.get("Fatima"))
contacts["Nadia"] = "01611234567"
print(contacts)

removed = contacts.pop("Rahim")
print("Removed:", removed)
print(contacts)
