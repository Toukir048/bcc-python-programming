print("=== Session 4: Loops ===")

print("\n--- range() examples ---")
print(list(range(5)))
print(list(range(1, 6)))
print(list(range(0, 10, 2)))
print(list(range(10, 0, -1)))

print("\n--- for loop with range ---")
for i in range(1, 6):
    print("Number:", i)

print("\n--- for loop with list ---")
fruits = ["Apple", "Mango", "Banana", "Orange", "Litchi"]
for fruit in fruits:
    print(fruit)

print("\n--- for loop with string ---")
word = "PYTHON"
for letter in word:
    print(letter)

print("\n--- even numbers 2 to 20 ---")
for n in range(2, 21, 2):
    print(n, end=" ")
print()

print("\n--- countdown ---")
for n in range(10, 0, -1):
    print(n, end=" ")
print("Go!")

print("\n--- sum and average of 5 numbers ---")
total = 0
for i in range(1, 6):
    num = float(input(f"Enter number {i}: "))
    total += num
average = total / 5
print(f"Sum: {total}")
print(f"Average: {average:.2f}")

print("\n--- multiplication table ---")
number = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")

print("\n--- vowel counter ---")
text = input("Enter a word: ")
vowel_count = 0
for ch in text.lower():
    if ch in "aeiou":
        vowel_count += 1
print(f"Vowels in {text}: {vowel_count}")

print("\n--- while loop 1 to 5 ---")
i = 1
while i <= 5:
    print(i)
    i += 1

print("\n--- age validation using while ---")
age = int(input("Enter your age (1-120): "))
while age < 1 or age > 120:
    print("Invalid age. Try again.")
    age = int(input("Enter your age (1-120): "))
print(f"Recorded age: {age}")

print("\n--- password check with 3 attempts ---")
correct_password = "bd2024"
attempts = 0
while attempts < 3:
    password = input("Enter password: ")
    attempts += 1
    if password == correct_password:
        print("Access granted")
        break
    else:
        print("Wrong password")
if attempts == 3 and password != correct_password:
    print("Account locked")

print("\n--- break example ---")
students = ["Ahmed", "Fatima", "Rahim", "Nadia", "Karim"]
search = input("Enter a name to search: ")
for name in students:
    if name == search:
        print(f"{search} found")
        break
else:
    print(f"{search} not found")

print("\n--- continue example ---")
for i in range(1, 21):
    if i % 3 == 0:
        continue
    if i == 15:
        break
    print(i, end=" ")
print()

print("\n--- pass example ---")
for i in range(3):
    pass
print("pass executed")

print("\n--- nested loops ---")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"i={i}, j={j}", end="  ")
    print()

print("\n--- right triangle pattern ---")
rows = int(input("Enter number of rows: "))
for i in range(1, rows + 1):
    print("*" * i)

print("\n--- multiplication table grid ---")
print("   ", end="")
for j in range(1, 6):
    print(f"{j:4}", end="")
print()
print("   " + "-" * 20)
for i in range(1, 6):
    print(f"{i} | ", end="")
    for j in range(1, 6):
        print(f"{i * j:4}", end="")
    print()

print("\n--- student grade report ---")
student_count = int(input("How many students? "))
total_marks = 0
passed = 0
failed = 0

for i in range(1, student_count + 1):
    print(f"\nStudent {i}")
    name = input("Name: ")
    marks = float(input("Marks: "))

    while marks < 0 or marks > 100:
        print("Invalid marks")
        marks = float(input("Re-enter marks: "))

    total_marks += marks

    if marks >= 80:
        grade = "A+"
        status = "PASS"
    elif marks >= 70:
        grade = "A"
        status = "PASS"
    elif marks >= 60:
        grade = "B"
        status = "PASS"
    elif marks >= 50:
        grade = "C"
        status = "PASS"
    elif marks >= 40:
        grade = "D"
        status = "PASS"
    else:
        grade = "F"
        status = "FAIL"

    if status == "PASS":
        passed += 1
    else:
        failed += 1

    print(f"{name} | {marks} | {grade} | {status}")

print("\nClass Summary")
print(f"Total Students: {student_count}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")
print(f"Class Average: {total_marks / student_count:.1f}")

print("\n--- shopping cart system ---")
products = {
    "1": ("Rice (1 kg)", 65.0),
    "2": ("Cooking Oil (1L)", 180.0),
    "3": ("Sugar (1 kg)", 85.0),
    "4": ("Dal (500g)", 75.0),
    "5": ("Salt (500g)", 25.0)
}

cart = []
cart_total = 0.0

while True:
    print("\nProduct List")
    for code, (name, price) in products.items():
        print(f"{code}. {name} - {price:.2f} BDT")
    print("0. Checkout")

    choice = input("Enter product code: ").strip()

    if choice == "0":
        break

    if choice not in products:
        print("Invalid code")
        continue

    qty = int(input("Quantity: "))
    if qty <= 0:
        print("Quantity must be at least 1")
        continue

    name, price = products[choice]
    item_total = price * qty
    cart.append((name, qty, item_total))
    cart_total += item_total
    print(f"Added: {name} x{qty} = {item_total:.2f} BDT")

print("\nReceipt")
for name, qty, total in cart:
    print(f"{name:<20} x{qty}  {total:>8.2f} BDT")
print(f"Subtotal: {cart_total:.2f} BDT")

if cart_total >= 1000:
    discount = cart_total * 0.10
    cart_total -= discount
    print(f"Discount: -{discount:.2f} BDT")

vat = cart_total * 0.05
cart_total += vat
print(f"VAT: {vat:.2f} BDT")
print(f"Total: {cart_total:.2f} BDT")

paid = float(input("Amount paid: "))
while paid < cart_total:
    print("Insufficient amount")
    paid = float(input("Amount paid: "))

change = paid - cart_total
print(f"Change: {change:.2f} BDT")
print("Thank you")
