# ==============================================================================
# Assignment 5: Functions (7 Questions)
# Covers: Defining functions, parameters, default arguments, return values, and calling functions from other functions.
# ==============================================================================
import math


# Q1: Greeting function (Easy) - Write greet(name, city="Islamabad") returning 'Hello <name> from <city>!'; call with default and custom city.
def greet(name, city="Islamabad"):
    """Return a greeting message with name and city."""
    return f"Hello {name} from {city}!"


# Q2: Area calculator (Easy) - Write rectangle_area(length, width) and circle_area(radius) rounded to 2 decimal places.
def rectangle_area(length, width):
    """Return the area of a rectangle."""
    return length * width


def circle_area(radius):
    """Return the area of a circle rounded to 2 decimal places."""
    return round(math.pi * (radius ** 2), 2)


# Q3: Prime check (Medium) - Write is_prime(n) returning True/False and use it to print all primes between 1 and 50.
def is_prime(n):
    """Return True if n is a prime number, otherwise False."""
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


# Q4: List statistics (Medium) - Write get_stats(numbers) returning (min, max, average) and unpack the result.
def get_stats(numbers):
    """Return (minimum, maximum, average) of a non-empty list of numbers."""
    if not numbers:
        raise ValueError("numbers list cannot be empty")
    minimum = min(numbers)
    maximum = max(numbers)
    average = sum(numbers) / len(numbers)
    return minimum, maximum, average


# Q5: Temperature converter (Medium) - Write celsius_to_fahrenheit(c), fahrenheit_to_celsius(f), and convert(value, unit).
def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit."""
    return (c * 9 / 5) + 32


def fahrenheit_to_celsius(f):
    """Convert Fahrenheit to Celsius."""
    return (f - 32) * 5 / 9


def convert(value, unit):
    """Convert temperature based on unit ('C' or 'F')."""
    normalized_unit = unit.strip().upper()
    if normalized_unit == "C":
        return celsius_to_fahrenheit(value)
    if normalized_unit == "F":
        return fahrenheit_to_celsius(value)
    raise ValueError("Invalid unit. Use 'C' or 'F'.")


# Q6: String utility (Medium) - Write count_vowels(text) and reverse_words(sentence) reversing word order, not letters.
def count_vowels(text):
    """Count and return the number of vowels in text."""
    vowels = "aeiou"
    count = 0
    for ch in text.lower():
        if ch in vowels:
            count += 1
    return count


def reverse_words(sentence):
    """Reverse the order of words in a sentence."""
    return " ".join(sentence.split()[::-1])


# Q7: Grade report (Hard) - Write calculate_grade(marks) using Assignment 3 Q4 rules and report(students) printing grades and pass count.
def calculate_grade(marks):
    """Return grade using Assignment 3 Q4 rules."""
    if marks < 0 or marks > 100:
        return "Invalid marks"
    if marks >= 90:
        return "A+"
    if marks >= 80:
        return "A"
    if marks >= 70:
        return "B"
    if marks >= 60:
        return "C"
    if marks >= 50:
        return "D"
    return "Fail"


def report(students):
    """Print each student's name, marks, grade, and total passed count."""
    passed_count = 0
    for name, marks in students.items():
        grade = calculate_grade(marks)
        print(f"{name}: Marks = {marks}, Grade = {grade}")
        if 50 <= marks <= 100:
            passed_count += 1
    print(f"Total passed: {passed_count}")


if __name__ == "__main__":
    # Q1 demo
    print(greet("Ali"))
    print(greet("Sara", "Lahore"))

    # Q2 demo
    print(f"Rectangle area (5x3): {rectangle_area(5, 3)}")
    print(f"Circle area (r=7): {circle_area(7)}")

    # Q3 demo
    primes = [n for n in range(1, 51) if is_prime(n)]
    print(f"Primes (1-50): {primes}")

    # Q4 demo
    low, high, avg = get_stats([10, 20, 30, 40])
    print(f"Min: {low}, Max: {high}, Average: {avg}")

    # Q5 demo
    print(f"100 C -> {convert(100, 'C')} F")
    print(f"212 F -> {convert(212, 'F')} C")

    # Q6 demo
    print(f"Vowels in 'Education': {count_vowels('Education')}")
    print(f"Reversed words: {reverse_words('I love Python')}")

    # Q7 demo
    sample_students = {"Ali": 85, "Sara": 92, "Usman": 45, "Ayesha": 68}
    report(sample_students)

