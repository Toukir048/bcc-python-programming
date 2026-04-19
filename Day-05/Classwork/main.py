print("=== Session 5: Lists ===")

print("\n--- creating lists ---")
empty_list = []
students = ["Ahmed", "Fatima", "Rahim", "Nadia", "Karim"]
marks = [85, 92, 67, 78, 55]
prices = [25.50, 180.00, 65.75, 99.99]
student_info = ["Ahmed Rahman", 22, 3.75, True, "CSE"]
chars = list("Python")
numbers = list(range(1, 11))

print(empty_list)
print(students)
print(marks)
print(prices)
print(student_info)
print(chars)
print(numbers)
print(len(students))

print("\n--- list indexing ---")
print(students[0])
print(students[1])
print(students[-1])
print(students[-2])
students[2] = "Rohim"
students[-1] = "Kabir"
print(students)

print("\n--- list slicing ---")
marks = [85, 92, 67, 78, 55, 91, 73, 88]
print(marks[0:3])
print(marks[3:6])
print(marks[2:])
print(marks[:4])
print(marks[:])
print(marks[::2])
print(marks[1::2])
print(marks[::-1])
print(marks[-3:])
print(marks[-4:-1])

top_3 = marks[:3]
print(top_3)
marks[0:2] = [90, 95]
print(marks)

print("\n--- adding items ---")
fruits = ["Mango", "Banana", "Apple"]
print(fruits)
fruits.append("Orange")
print(fruits)
fruits.insert(1, "Litchi")
print(fruits)
fruits.insert(0, "Jackfruit")
print(fruits)
fruits.extend(["Guava", "Pineapple"])
print(fruits)

print("\n--- removing items ---")
numbers = [10, 20, 30, 20, 40, 50, 20]
numbers.remove(20)
print(numbers)
last = numbers.pop()
print(last)
print(numbers)
removed = numbers.pop(1)
print(removed)
print(numbers)
del numbers[0]
print(numbers)
del numbers[0:2]
print(numbers)
numbers.clear()
print(numbers)

print("\n--- searching and information ---")
scores = [85, 92, 67, 78, 92, 55, 92]
print(scores.index(92))
print(scores.index(92, 2))
print(scores.count(92))
print(92 in scores)
print(100 not in scores)
print(len(scores))
print(min(scores))
print(max(scores))
print(sum(scores))
print(sum(scores) / len(scores))

print("\n--- sorting and ordering ---")
values = [64, 25, 12, 22, 11]
values.sort()
print(values)
values.sort(reverse=True)
print(values)

original = [64, 25, 12, 22, 11]
sorted_list = sorted(original)
print(sorted_list)
print(original)

names = ["Rahim", "Ahmed", "Nadia", "Fatima", "Karim"]
names.sort()
print(names)
names.sort(reverse=True)
print(names)
names.sort(key=len)
print(names)

nums = [1, 2, 3, 4, 5]
nums.reverse()
print(nums)

print("\n--- copying lists ---")
original = [1, 2, 3, 4, 5]
copy1 = original.copy()
copy1.append(6)
print(original)
print(copy1)

copy2 = original
copy2.append(99)
print(original)
print(copy2)

safe_copy1 = original.copy()
safe_copy2 = original[:]
safe_copy3 = list(original)
print(safe_copy1)
print(safe_copy2)
print(safe_copy3)

print("\n--- nested lists ---")
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix)
print(matrix[0])
print(matrix[1])
print(matrix[2])
print(matrix[0][0])
print(matrix[0][2])
print(matrix[1][1])
print(matrix[2][0])
matrix[1][1] = 99
print(matrix)

print("\n--- student records ---")
student_records = [
    ["Ahmed Rahman", "CSE", 3.85, "Dhaka"],
    ["Fatima Begum", "EEE", 3.92, "Chittagong"],
    ["Rahim Uddin", "BBA", 2.75, "Sylhet"],
    ["Nadia Islam", "CSE", 3.67, "Dhaka"],
    ["Karim Sheikh", "EEE", 3.10, "Rajshahi"]
]

for student in student_records:
    name = student[0]
    dept = student[1]
    cgpa = student[2]
    city = student[3]
    print(f"{name:<20} {dept:<5} CGPA:{cgpa}  {city}")

print("\nTop Students")
for student in student_records:
    if student[2] > 3.5:
        print(f"{student[0]} - CGPA: {student[2]}")

total_cgpa = 0
for student in student_records:
    total_cgpa += student[2]
print(f"Class Average CGPA: {total_cgpa / len(student_records):.2f}")

print("\n--- matrix with nested loops ---")
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for row in matrix:
    for item in row:
        print(item, end=" ")
    print()

total = 0
for row in matrix:
    for item in row:
        total += item
print(f"Sum of all: {total}")

print("\n--- list comprehension ---")
squares = []
for n in range(1, 11):
    squares.append(n ** 2)
print(squares)

squares = [n ** 2 for n in range(1, 11)]
print(squares)

even_squares = [n ** 2 for n in range(1, 11) if n % 2 == 0]
print(even_squares)

all_marks = [85, 45, 92, 38, 67, 72, 29, 88]
passing = [m for m in all_marks if m >= 50]
failing = [m for m in all_marks if m < 50]
print(passing)
print(failing)

names = ["ahmed", "fatima", "rahim", "nadia"]
upper_names = [name.title() for name in names]
print(upper_names)

cities = ["Dhaka", "Chittagong", "Sylhet", "Rajshahi"]
with_len = [(city, len(city)) for city in cities]
print(with_len)

print("\n--- searching and filtering ---")
students = ["Ahmed", "Fatima", "Rahim", "Nadia", "Karim", "Alia"]
marks = [85, 92, 45, 78, 55, 38]
student_marks = list(zip(students, marks))
for name, mark in student_marks:
    print(f"{name}: {mark}")

max_marks = max(marks)
top_index = marks.index(max_marks)
print(f"Top student: {students[top_index]} with {max_marks} marks")

print("Failed students")
for i in range(len(students)):
    if marks[i] < 50:
        print(f"{students[i]} - {marks[i]}")

passed = sum(1 for mark in marks if mark >= 50)
failed = len(marks) - passed
print(f"Passed: {passed}, Failed: {failed}")

search_name = input("Enter student name to search: ")
found = -1
for i, name in enumerate(students):
    if name.lower() == search_name.lower():
        found = i
        break

if found != -1:
    print(f"Found {students[found]} at index {found}, marks: {marks[found]}")
else:
    print("Student not found")

print("\n--- shopping cart system ---")
catalogue = [
    ["Rice (1kg)", 65],
    ["Cooking Oil", 180],
    ["Sugar (1kg)", 85],
    ["Dal (500g)", 75],
    ["Salt (500g)", 25],
    ["Biscuit", 35]
]

cart = []

print("Available Products")
for i, item in enumerate(catalogue, 1):
    print(f"{i}. {item[0]:<15} {item[1]:>5} BDT")

for _ in range(3):
    product_num = int(input("Enter product number: "))
    qty = int(input("Enter quantity: "))

    if 1 <= product_num <= len(catalogue) and qty > 0:
        item = catalogue[product_num - 1]
        found = False
        for c in cart:
            if c[0] == item[0]:
                c[1] += qty
                found = True
                break
        if not found:
            cart.append([item[0], qty, item[1]])
    else:
        print("Invalid product or quantity")

print("\nYour Cart")
total = 0
for item in cart:
    subtotal = item[1] * item[2]
    print(f"{item[0]:<15} x{item[1]} @ {item[2]} = {subtotal} BDT")
    total += subtotal

discount = total * 0.10 if total >= 500 else 0
print(f"Subtotal: {total} BDT")
if discount > 0:
    print(f"Discount: -{discount:.0f} BDT")
print(f"Total: {total - discount:.0f} BDT")
