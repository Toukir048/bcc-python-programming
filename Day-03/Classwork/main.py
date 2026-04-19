print("=== Session 3: CONDITIONAL STATEMENTS ===")
print("=" * 40)

# Topic 1: if statement
print("\nTopic 1: if Statement")
age = 20
if age >= 18:
    print("You are an adult.")
    print("You can vote in elections.")
print("Program finished.")

age = 15
if age >= 18:
    print("You are an adult.")
    print("You can vote.")
print("Program finished.")

marks = 85
if marks >= 80:
    print("Grade: A+ — Excellent!")
if marks >= 60:
    print("You have passed the exam.")
if marks < 40:
    print("You have failed. Please study harder.")
if marks == 100:
    print("Perfect score! Outstanding!")

# Topic 2: if-else statement
print("\nTopic 2: if-else Statement")
marks = int(input("Enter your marks: "))
if marks >= 50:
    print("Congratulations! You have PASSED.")
else:
    print("Sorry, you have FAILED. Try again next time.")

number = int(input("Enter any number: "))
if number % 2 == 0:
    print(number, "is an EVEN number.")
else:
    print(number, "is an ODD number.")

correct_password = "python123"
user_input = input("Enter your password: ")
if user_input == correct_password:
    print("Login successful! Welcome.")
else:
    print("Wrong password! Access denied.")

num = float(input("Enter a number: "))
if num >= 0:
    print("The number is Positive (or Zero).")
else:
    print("The number is Negative.")

# Topic 3: if-elif-else
print("\nTopic 3: if-elif-else")
marks = int(input("Enter your exam marks (0-100): "))
if marks >= 80:
    print("Grade: A+ — Excellent!")
elif marks >= 70:
    print("Grade: A — Very Good!")
elif marks >= 60:
    print("Grade: B — Good")
elif marks >= 50:
    print("Grade: C — Average")
elif marks >= 40:
    print("Grade: D — Below Average")
else:
    print("Grade: F — Failed. Please study harder.")

day = input("Enter day name: ").strip().capitalize()
if day == "Friday":
    print("Today is Friday — Jummah day!")
elif day == "Saturday" or day == "Sunday":
    print("Weekend! No classes.")
elif day in ["Monday", "Tuesday", "Wednesday", "Thursday"]:
    print("Weekday — Classes are running.")
else:
    print("Invalid day name entered.")

weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in meters: "))
bmi = weight / (height ** 2)
print(f"Your BMI is: {bmi:.1f}")
if bmi < 18.5:
    print("Category: Underweight")
elif bmi < 25.0:
    print("Category: Normal weight — Healthy!")
elif bmi < 30.0:
    print("Category: Overweight")
else:
    print("Category: Obese — Please consult a doctor.")

# Topic 4: logical operators
print("\nTopic 4: Logical Operators")
age = int(input("Enter age: "))
has_nid = input("Do you have National ID? (yes/no): ").lower()
if age >= 18 and has_nid == "yes":
    print("You can open a bank account.")
else:
    print("You do not meet the requirements.")

is_student = input("Are you a student? (yes/no): ").lower()
is_senior = input("Are you above 60? (yes/no): ").lower()
if is_student == "yes" or is_senior == "yes":
    print("You get a 20% discount!")
else:
    print("No discount available.")

is_raining = False
if not is_raining:
    print("No rain — good time for a walk!")
else:
    print("It is raining. Stay inside.")

cgpa = float(input("Enter your CGPA: "))
failed_courses = int(input("How many courses have you failed? "))
attendance = int(input("Enter your attendance percentage: "))
if cgpa >= 3.5 and failed_courses == 0 and attendance >= 75:
    print("Congratulations! You are eligible for the scholarship.")
elif cgpa >= 3.0 and failed_courses == 0:
    print("You may qualify for partial scholarship. Check with admin.")
else:
    print("Sorry, you do not meet scholarship criteria.")

# Topic 5: nested conditions
print("\nTopic 5: Nested Conditions")
age = int(input("Enter your age: "))
if age >= 18:
    voter_id = input("Do you have a voter ID? (yes/no): ").lower()
    if voter_id == "yes":
        print("You can vote!")
    else:
        print("Get a voter ID first.")
else:
    print("Too young to vote.")

print("\n=== Welcome to Python Bank ATM ===")
correct_pin = "1234"
balance = 15000
entered_pin = input("Please enter your 4-digit PIN: ")
if entered_pin == correct_pin:
    print("PIN correct. Access granted.")
    print(f"Your current balance is: {balance} BDT")
    amount = int(input("Enter amount to withdraw: "))
    if amount <= 0:
        print("Error: Enter a positive amount.")
    elif amount > balance:
        print("Insufficient balance!")
    elif amount % 500 != 0:
        print("ATM dispenses notes of 500 BDT only.")
    else:
        balance = balance - amount
        print(f"Please collect {amount} BDT.")
        print(f"Remaining balance: {balance} BDT")
else:
    print("Wrong PIN! Access denied.")
    print("Your card has been blocked for security.")

name = input("\nEnter student name: ")
theory = int(input("Enter theory marks (out of 100): "))
practical = int(input("Enter practical marks (out of 50): "))
if theory < 0 or theory > 100:
    print("Error: Theory marks must be between 0 and 100.")
elif practical < 0 or practical > 50:
    print("Error: Practical marks must be between 0 and 50.")
else:
    total = theory + practical
    if theory >= 40:
        if practical >= 20:
            print(f"\n=== Result for {name} ===")
            print(f"Theory: {theory}/100")
            print(f"Practical: {practical}/50")
            print(f"Total: {total}/150")
            if total >= 120:
                print("Grade: A+ — Outstanding!")
            elif total >= 100:
                print("Grade: A — Excellent!")
            elif total >= 80:
                print("Grade: B — Good")
            else:
                print("Grade: C — Pass")
        else:
            print(f"FAIL: {name} failed the practical component.")
    else:
        print(f"FAIL: {name} failed the theory component.")

# Topic 6: practical problems
print("\nTopic 6: Practical Problems")
print("\n=== Electricity Bill Calculator ===")
customer_name = input("Customer Name: ")
units = float(input("Enter units consumed this month: "))
if units <= 50:
    bill = units * 3.50
    rate_note = "3.50/unit (Low slab)"
elif units <= 100:
    bill = units * 5.00
    rate_note = "5.00/unit (Medium slab)"
elif units <= 200:
    bill = units * 6.50
    rate_note = "6.50/unit (High slab)"
else:
    bill = units * 9.00
    rate_note = "9.00/unit (Premium slab)"
vat = bill * 0.15
total = bill + vat
is_late = input("Is payment late? (yes/no): ").lower()
if is_late == "yes":
    late_charge = 50
    total = total + late_charge
else:
    late_charge = 0
print()
print(f"Customer    : {customer_name}")
print(f"Units used  : {units}")
print(f"Rate        : {rate_note}")
print(f"Base bill   : {bill:.2f} BDT")
print(f"VAT (15%)   : {vat:.2f} BDT")
print(f"Late charge : {late_charge:.2f} BDT")
print(f"Total bill  : {total:.2f} BDT")

print("\n=== University Admission System ===")
name = input("Applicant Name: ")
ssc_gpa = float(input("SSC GPA (out of 5.0): "))
hsc_gpa = float(input("HSC GPA (out of 5.0): "))
age = int(input("Age: "))
dept = input("Preferred Dept (CSE/EEE/BBA/ENG): ").upper()
if age > 22:
    print("Sorry, maximum age for admission is 22.")
else:
    combined_gpa = (ssc_gpa + hsc_gpa) / 2
    if dept == "CSE" or dept == "EEE":
        required_gpa = 4.5
    elif dept == "BBA":
        required_gpa = 4.0
    elif dept == "ENG":
        required_gpa = 3.5
    else:
        print("Invalid department entered.")
        required_gpa = 99
    if combined_gpa >= required_gpa:
        print(f"\nCongratulations {name}!")
        print(f"You are ELIGIBLE for {dept} department.")
        print(f"Your combined GPA: {combined_gpa:.2f}")
        if combined_gpa >= 4.8:
            print("Merit Scholarship: You qualify for 50% waiver!")
    else:
        print(f"\nSorry {name}.")
        print(f"Required GPA for {dept}: {required_gpa}")
        print(f"Your combined GPA: {combined_gpa:.2f}")
        print(f"Shortfall: {required_gpa - combined_gpa:.2f} GPA points.")

print("\n=== Python Shop — Checkout System ===")
item = input("Item name: ")
price = float(input("Enter original price (BDT): "))
quantity = int(input("Enter quantity: "))
total_before = price * quantity
member = input("Membership (gold/silver/none): ").lower()
coupon = input("Enter coupon code (or press Enter to skip): ").upper()
discount_percent = 0
if member == "gold":
    discount_percent = 20
elif member == "silver":
    discount_percent = 10
if coupon == "SAVE10":
    discount_percent = discount_percent + 10
elif coupon == "NEWUSER":
    discount_percent = discount_percent + 15
if quantity >= 5:
    discount_percent = discount_percent + 5
if discount_percent > 40:
    discount_percent = 40
    print("Maximum discount of 40% applied.")
discount_amount = total_before * (discount_percent / 100)
total_after = total_before - discount_amount
if total_after >= 500:
    delivery = "FREE"
else:
    delivery = "60 BDT"
print()
print("Order Summary")
print(f"Item      : {item} x {quantity}")
print(f"Subtotal  : {total_before:.2f} BDT")
print(f"Discount  : {discount_percent}% = -{discount_amount:.2f} BDT")
print(f"Total     : {total_after:.2f} BDT")
print(f"Delivery  : {delivery}")

import random

print("\n=== Number Guessing Game ===")
print("I am thinking of a number between 1 and 100.")
secret = random.randint(1, 100)
guess = int(input("Enter your guess: "))
if guess < 1 or guess > 100:
    print("Invalid! Please enter a number between 1 and 100.")
elif guess == secret:
    print(f"CORRECT! The number was {secret}. Amazing!")
elif guess < secret:
    difference = secret - guess
    if difference <= 5:
        print(f"Almost! Too LOW. You were only {difference} away!")
    elif difference <= 20:
        print("Too LOW! But you are close. Try again.")
    else:
        print("Way too LOW! Think bigger.")
else:
    difference = guess - secret
    if difference <= 5:
        print(f"Almost! Too HIGH. You were only {difference} away!")
    elif difference <= 20:
        print("Too HIGH! But you are close. Try again.")
    else:
        print("Way too HIGH! Think smaller.")
print(f"The secret number was: {secret}")
