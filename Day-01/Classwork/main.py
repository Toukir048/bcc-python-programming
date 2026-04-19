# Session 1 Classwork

# Topic 3: First Python Program
print("Hello, World!")
print("My name is Ahmed")
print("I am learning Python today")

print()

# Topic 4: Variables
name = "Ahmed"
age = 22
city = "Dhaka"
is_student = True
gpa = 3.75

print("Student Name:", name)
print("Age:", age)
print("City:", city)
print("Is Student?", is_student)
print("GPA:", gpa)

age = 23
print("Updated age:", age)
print("My name is", name, "and I am", age, "years old")

print()

# Topic 5: Data Types
age = 22
number_of_students = 45
year = 2024
negative_number = -10
zero = 0

print(type(age))
print(type(number_of_students))

a = 10
b = 3
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

print()

gpa = 3.75
price = 250.50
temperature = 36.6
negative_float = -2.5

print(type(gpa))

length = 5.5
width = 3.2
area = length * width
print("Area:", area)

x = 10
y = 2.5
result = x + y
print(result)
print(type(result))

print()

name = "Ahmed Rahman"
city = "Dhaka"
message = "I love Python!"
number_as_string = "123"

print(type(name))

first = "Hello"
second = " World"
combined = first + second
print(combined)
print("Ha" * 3)
print(len("Ahmed"))

word = "Python"
print(word[0])
print(word[1])
print(word[-1])

sentence1 = 'He said "Hello"'
sentence2 = "It's easy"
print(sentence1)
print(sentence2)

print()

is_student = True
is_passed = False
has_internet = True

print(type(is_student))

age = 20
print(age > 18)
print(age == 25)
print(age != 25)
print(age >= 20)

x = 5
print(x == 5)

print()

a = 100
b = 3.14
c = "Hello"
d = True

print(type(a))
print(type(b))
print(type(c))
print(type(d))

print()

# Topic 6: Type Casting
text_number = "25"
print(type(text_number))

converted = int(text_number)
print(type(converted))
print(converted + 5)

price_text = "199.99"
price = float(price_text)
print("Price:", price)
print(type(price))

whole = 7
decimal = float(whole)
print(decimal)

gpa = 3.87
gpa_int = int(gpa)
print(gpa_int)

age = 22
age_text = str(age)
print(type(age_text))
print("I am " + age_text + " years old")

print(int(True))
print(int(False))

num1 = "10"
num2 = "20"
print(num1 + num2)

result = int(num1) + int(num2)
print(result)

print()

# Topic 7: Input and Output
print("====================================")
print("    STUDENT PROFILE SYSTEM         ")
print("====================================")
print()

name = input("Enter your full name: ")
department = input("Enter your department: ")
city = input("Enter your city: ")
age = int(input("Enter your age: "))
roll = int(input("Enter your roll number: "))
cgpa = float(input("Enter your CGPA: "))

scholarship_input = input("Do you have scholarship? (yes/no): ")
has_scholarship = scholarship_input.lower() == "yes"

print()
print("====================================")
print("         YOUR PROFILE              ")
print("====================================")
print(f"Full Name     : {name}")
print(f"Department    : {department}")
print(f"City          : {city}")
print(f"Age           : {age} years")
print(f"Roll Number   : {roll}")
print(f"CGPA          : {cgpa}")
print(f"Scholarship   : {has_scholarship}")
print()

graduation_year = 2024 + (4 - (age - 18))
print(f"Estimated Graduation: {graduation_year}")

if cgpa >= 3.5:
    print("Status: Excellent Student! Well done.")
elif cgpa >= 2.5:
    print("Status: Good Standing.")
else:
    print("Status: Needs Improvement. Keep working hard!")

print()
print("Profile created successfully!")
