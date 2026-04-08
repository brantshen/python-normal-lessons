from datetime import datetime

enter_date = input("Enter your date of birth (YYYY-MM-DD): ")

dob = datetime.strptime(enter_date, "%Y-%m-%d")

today = datetime.today()

age = today.year - dob.year

if (today.month, today.day) < (dob.month, dob.day):
    age -= 1

print(f"You are {age} years old.")