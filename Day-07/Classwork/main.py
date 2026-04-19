print("=== Session 6: Functions ===")

# Basic function
def say_hello():
    print("Hello, everyone!")
    print("Welcome to Python functions!")

say_hello()
say_hello()


# Function with parameter
def greet_student(name):
    print(f"Good morning, {name}!")

greet_student("Ahmed")
greet_student("Fatima")


# Function with multiple parameters
def introduce(name, age, city):
    print(f"My name is {name}.")
    print(f"I am {age} years old.")
    print(f"I am from {city}.")
    print()

introduce("Ahmed", 22, "Dhaka")
introduce("Rahim", 25, "Sylhet")


# Function with return
def add_numbers(a, b):
    return a + b

total = add_numbers(10, 20)
print(total)
print(add_numbers(5, 7))


# Multiple return values
def get_min_max(numbers):
    return min(numbers), max(numbers)

low, high = get_min_max([45, 82, 67, 91, 55, 78])
print("Lowest:", low)
print("Highest:", high)


# Grade function
def calculate_grade(marks):
    if marks >= 80:
        return "A+"
    elif marks >= 70:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 50:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"

print(calculate_grade(85))
print(calculate_grade(62))
print(calculate_grade(35))


# Default argument
def greet(name, language="English"):
    if language == "English":
        print(f"Hello, {name}!")
    elif language == "Bangla":
        print(f"Assalamu Alaikum, {name}!")
    else:
        print(f"Hi, {name}!")

greet("Ahmed")
greet("Fatima", "Bangla")


# Keyword arguments
def book_ticket(name, destination, seat_class, date):
    print(f"Name: {name}")
    print(f"Destination: {destination}")
    print(f"Class: {seat_class}")
    print(f"Date: {date}")
    print()

book_ticket("Ahmed", "Dhaka", "Business", "2024-12-25")
book_ticket(date="2024-12-26", name="Rahim", seat_class="Economy", destination="Sylhet")


# Lambda
square = lambda x: x * x
add = lambda a, b: a + b
is_even = lambda n: n % 2 == 0

print(square(5))
print(add(10, 20))
print(is_even(8))
print(is_even(7))

students = [("Ahmed", 75), ("Fatima", 92), ("Rahim", 58), ("Nadia", 88)]
sorted_students = sorted(students, key=lambda s: s[1], reverse=True)
print(sorted_students)


# Scope
score = 0

def add_points(n):
    global score
    score += n

def reset_score():
    global score
    score = 0

def show_score():
    print("Score:", score)

show_score()
add_points(10)
show_score()
add_points(15)
show_score()
reset_score()
show_score()
