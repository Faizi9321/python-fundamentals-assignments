# ==============================================================================
# Assignment 3: Conditions (9 Questions)
# Covers: if, elif, else, comparison and logical operators, and nested conditions.
# ==============================================================================

# Q1: Positive, negative or zero (Easy) - Take a number as input and print whether it is positive, negative, or zero.
num = float(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# Q2: Even or odd (Easy) - Take a number as input and print whether it is even or odd.
even_odd_num = int(input("Enter an integer: "))
if even_odd_num % 2 == 0:
    print("Even")
else:
    print("Odd")

# Q3: Largest of three (Easy) - Take three numbers as input and print the largest without using max().
n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))
n3 = float(input("Enter third number: "))
if n1 >= n2 and n1 >= n3:
    largest = n1
elif n2 >= n1 and n2 >= n3:
    largest = n2
else:
    largest = n3
if largest.is_integer():
    largest = int(largest)
print(f"Largest: {largest}")

# Q4: Grade calculator (Medium) - Take marks (0-100) and print grade (90+ A+, 80-89 A, 70-79 B, 60-69 C, 50-59 D, <50 Fail, else Invalid marks).
marks = float(input("Enter marks (0-100): "))
if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("A+")
elif marks >= 80:
    print("A")
elif marks >= 70:
    print("B")
elif marks >= 60:
    print("C")
elif marks >= 50:
    print("D")
else:
    print("Fail")

# Q5: Leap year (Medium) - Take a year as input and print whether it is a leap year (divisible by 4 and not 100, or divisible by 400).
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap year")
else:
    print("Not a leap year")

# Q6: Login system (Medium) - Store username 'admin' and password '1234', take both as input and print Login successful, Wrong password, or User not found.
stored_username = "admin"
stored_password = "1234"
username_input = input("Enter username: ").strip()
password_input = input("Enter password: ").strip()
if username_input != stored_username:
    print("User not found")
elif password_input != stored_password:
    print("Wrong password")
else:
    print("Login successful")

# Q7: Electricity bill (Medium) - Charge Rs. 10/unit for first 100, Rs. 15/unit for next 100, Rs. 20/unit above 200 and print total bill.
units = float(input("Enter electricity units consumed: "))
if units < 0:
    print("Invalid units")
else:
    if units <= 100:
        bill = units * 10
    elif units <= 200:
        bill = (100 * 10) + ((units - 100) * 15)
    else:
        bill = (100 * 10) + (100 * 15) + ((units - 200) * 20)
    if bill.is_integer():
        print(f"Total bill: Rs. {int(bill)}")
    else:
        print(f"Total bill: Rs. {bill:.2f}")

# Q8: Triangle type (Hard) - Take three side lengths, check triangle validity, and print Equilateral, Isosceles, or Scalene.
s1 = float(input("Enter side 1: "))
s2 = float(input("Enter side 2: "))
s3 = float(input("Enter side 3: "))
if s1 <= 0 or s2 <= 0 or s3 <= 0 or (s1 + s2 <= s3) or (s1 + s3 <= s2) or (s2 + s3 <= s1):
    print("Not a valid triangle")
elif s1 == s2 == s3:
    print("Equilateral")
elif s1 == s2 or s2 == s3 or s1 == s3:
    print("Isosceles")
else:
    print("Scalene")

# Q9: Simple calculator (Hard) - Take two numbers and an operator (+, -, *, /, %), print result, and handle division by zero and invalid operators.
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /, %): ").strip()

result = None
if operator == "+":
    result = a + b
elif operator == "-":
    result = a - b
elif operator == "*":
    result = a * b
elif operator == "/":
    if b == 0:
        print("Error: Division by zero is not allowed.")
    else:
        result = a / b
elif operator == "%":
    if b == 0:
        print("Error: Modulo by zero is not allowed.")
    else:
        result = a % b
else:
    print("Error: Invalid operator. Please use +, -, *, /, or %.")

if result is not None:
    if result.is_integer():
        result = int(result)
    print(f"Result: {result}")
