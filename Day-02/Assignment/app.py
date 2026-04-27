full_name = input("Enter full name: ")
profession = input("Enter profession: ")
phone = input("Enter phone number: ")
email = input("Enter email: ")
city = input("Enter city: ")

formatted_name = full_name.title()
formatted_profession = profession.upper()

email_valid = "@" in email and "." in email
phone_valid = phone.isdigit() and len(phone) == 11

print("\n" + "=" * 40)
print(f"{'NAME CARD':^40}")
print("=" * 40)
print(f"{'Name:':<15}{formatted_name:<25}")
print(f"{'Profession:':<15}{formatted_profession:<25}")
print(f"{'Phone:':<15}{phone:<25}")
print(f"{'Email:':<15}{email:<25}")
print(f"{'City:':<15}{city.title():<25}")
print("-" * 40)
print(f"{'Email Valid:':<15}{str(email_valid):<25}")
print(f"{'Phone Valid:':<15}{str(phone_valid):<25}")
print("=" * 40)

print(f"\nName backwards: {formatted_name[::-1]}")
print(f"Name character count: {len(formatted_name)}")
print(f"Profession character count: {len(formatted_profession)}")
print(f"Phone character count: {len(phone)}")
print(f"Email character count: {len(email)}")
print(f"City character count: {len(city)}")