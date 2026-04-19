print("=== Session 2: OPERATORS AND STRINGS ===")
print("=" * 40)

# Arithmetic operators
print("\nArithmetic Operators")
a = 17
b = 5
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

price = 150
quantity = 3
total = price * quantity
print(f"Total: {total} BDT")

number = 27
print("Even" if number % 2 == 0 else "Odd")

# Comparison operators
print("\nComparison Operators")
x = 10
y = 20
print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= 10)
print(x <= 5)

age = 18
print(age == 18)
print(age == 20)

name = "Ahmed"
print(name == "Ahmed")
print(name == "ahmed")
print(name != "Fatima")

# Logical operators
print("\nLogical Operators")
age = 22
cgpa = 3.8
if age >= 18 and cgpa >= 3.5:
    print("Eligible for scholarship!")

is_student = True
is_teacher = False
if is_student or is_teacher:
    print("You have campus access.")

is_raining = False
if not is_raining:
    print("Good day to go outside!")

marks = 75
attendance = 80
if marks >= 50 and attendance >= 75:
    print("Eligible to sit for final exam.")
else:
    print("Not eligible.")

# Assignment operators
print("\nAssignment Operators")
score = 100
score += 10
score -= 5
score *= 2
score //= 3
score %= 9
score **= 2
print(score)

total = 0
total += 150
total += 230
total += 95
print(f"Cart total: {total} BDT")

# Identity, membership, bitwise
print("\nIdentity, Membership, Bitwise")
list_a = [1, 2, 3]
list_b = [1, 2, 3]
list_c = list_a
print(list_a == list_b)
print(list_a is list_b)
print(list_a is list_c)

result = None
if result is None:
    print("No result yet.")

fruits = ["mango", "banana", "litchi"]
print("mango" in fruits)
print("apple" not in fruits)

email = "ahmed@gmail.com"
print("@" in email)
print(".com" in email)

bit_x = 6
bit_y = 3
print(bit_x & bit_y)
print(bit_x | bit_y)
print(bit_x ^ bit_y)
print(~bit_x)
print(bit_x << 1)
print(bit_x >> 1)

# String creation and basic operations
print("\nString Creation and Basics")
name1 = 'Ahmed Rahman'
name2 = "Fatima Begum"
city = "Cox's Bazar"
poem = '''Roses are red,
Violets are blue,
Python is great,
And so are you!'''
address = """House 12, Road 5,
Dhanmondi,
Dhaka 1205"""
print(name1)
print(name2)
print(city)
print(poem)
print(address)

phone = "01711234567"
number_value = 1711234567
print(type(phone))
print(type(number_value))

print("Line 1\nLine 2\nLine 3")
print("Name:\tAhmed")
print("C:\\Users\\Ahmed")
print('It\'s a beautiful day!')
print("He said \"Hello!\"")
path = r"C:\Users\Ahmed\Desktop"
print(path)

text = "Hello, Bangladesh!"
print(len(text))

first = "Ahmed"
last = "Rahman"
full = first + " " + last
print(full)
print("=" * 30)

sentence = "I love Python programming"
print("Python" in sentence)
print("Java" in sentence)

# Indexing and slicing
print("\nIndexing and Slicing")
word = "PYTHON"
print(word[0])
print(word[1])
print(word[3])
print(word[5])
print(word[-1])
print(word[-2])
print(word[-6])

name = "Ahmed Rahman"
print(name[0])
print(name[-1])

text = "Hello, Bangladesh!"
print(text[0:5])
print(text[7:16])
print(text[7:])
print(text[:5])
print(text[:])
print(text[-10:])
print(text[:-1])

letters = "abcdefghij"
print(letters[::2])
print(letters[1::2])

message = "Python"
print(message[::-1])

student_id = "CSE2024001"
print(student_id[:3])
print(student_id[3:7])
print(student_id[7:])

# String methods
print("\nString Methods")
text = "hello, bangladesh! WELCOME to PYTHON."
print(text.upper())
print(text.lower())
print(text.title())
print(text.capitalize())
print(text.swapcase())

sentence = "Python is fun and Python is powerful"
print(sentence.find("Python"))
print(sentence.find("Java"))
print(sentence.rfind("Python"))
print(sentence.index("fun"))
print(sentence.count("Python"))
print(sentence.count("is"))

email = "ahmed@gmail.com"
print(email.startswith("ahmed"))
print(email.endswith(".com"))
print(email.endswith(".bd"))

dirty = "   Hello, World!   "
print(dirty.strip())
print(dirty.lstrip())
print(dirty.rstrip())

code = "###Python###"
print(code.strip("#"))

message = "I love Java. Java is great. Java is fast."
print(message.replace("Java", "Python"))
print(message.replace("Java", "Python", 1))

sentence = "Ahmed Rahman CSE 3.75 Dhaka"
parts = sentence.split()
print(parts)

csv_line = "Ahmed,CSE,3.75,Dhaka"
data = csv_line.split(",")
print(data)
print(data[0])
print(data[1])
print(float(data[2]))

full_text = "first last extra words"
print(full_text.split(" ", 1))

words = ["Python", "is", "awesome"]
print(" ".join(words))
print(",".join(["Ahmed", "CSE", "3.75"]))
print("".join(["H", "e", "l", "l", "o"]))

print("Ahmed".isalpha())
print("Ahmed123".isalpha())
print("12345".isdigit())
print("123.45".isdigit())
print("Ahmed123".isalnum())
print("Ahmed 123".isalnum())
print("   ".isspace())
print("PYTHON".isupper())
print("python".islower())
print("Python Is Fun".istitle())

title = "RESULT CARD"
print(title.center(40))
print(title.center(40, "="))
print("Ahmed".ljust(20) + "85".rjust(5))
print("7".zfill(4))
print("42".zfill(6))

# Immutability
print("\nString Immutability")
original = "hello world"
new_text = original.upper()
print(original)
print(new_text)

name = "ahmed"
name = name.capitalize()
print(name)

word = "Python"
print(id(word))
word = word.upper()
print(id(word))

name = "ahmed rahman"
name.upper()
name.replace("ahmed", "Ahmed")
print(name)

name = name.upper()
print(name)

messy_input = "   AHMED RAHMAN   "
clean = messy_input.strip().lower().title()
print(clean)

# String formatting
print("\nString Formatting")
name = "Ahmed"
age = 22
marks = 87.5
city = "Dhaka"

print(f"Hello, {name}!")
print(f"Age: {age}")
print(f"Next year age: {age + 1}")
print(f"Doubled marks: {marks * 2}")
print(f"Upper name: {name.upper()}")
print(f"Name length: {len(name)}")
print(f"{name} is {age} years old and lives in {city}.")

pi = 3.14159265
count = 1000000
print(f"Pi (2 decimal): {pi:.2f}")
print(f"Pi (4 decimal): {pi:.4f}")
print(f"Count: {count:,}")
print(f"Count with decimals: {count:,.2f}")
print(f"|{name:>20}|")
print(f"|{name:<20}|")
print(f"|{name:^20}|")

roll = 7
ratio = 0.875
print(f"Roll: {roll:04d}")
print(f"Score: {ratio:.1%}")

print("Hello, {}! You are {} years old.".format("Ahmed", 22))
print("{0} and {1} are friends. {1} knows {0}.".format("Ahmed", "Rahim"))
template = "Name: {name}, Dept: {dept}, CGPA: {cgpa}"
print(template.format(name="Ahmed", dept="CSE", cgpa=3.75))
print("Pi = {:.3f}".format(pi))

print("Name: %s" % name)
print("Age: %d" % age)
print("Marks: %.2f" % marks)
print("Name: %s, Age: %d, Marks: %.2f" % (name, age, marks))
