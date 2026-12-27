# ==============================================================================
# Assignment 4: Dictionaries (9 Questions)
# Covers: Creating dictionaries, accessing/updating keys, get(), keys(), values(), items(), and nested dictionaries.
# ==============================================================================

# Q1: Student profile (Easy) - Create a dict with name, age, city, course; print each value, update city, and add key 'batch'.
student = {
    "name": "Ali",
    "age": 20,
    "city": "Karachi",
    "course": "Python",
}
for key, value in student.items():
    print(f"{key}: {value}")
student["city"] = "Lahore"
student["batch"] = "Batch 12"
print(f"Updated student: {student}")

# Q2: Safe access (Easy) - Print the value of 'email' from person using get() so it shows 'Not available' instead of crashing.
person = {"name": "Ali", "age": 22}
print(f"Email: {person.get('email', 'Not available')}")

# Q3: Loop through items (Easy) - Print each fruit and its price in the format 'apple: Rs. 250'.
prices = {"apple": 250, "banana": 120, "mango": 300}
for fruit, price in prices.items():
    print(f"{fruit}: Rs. {price}")

# Q4: Total bill (Medium) - Calculate and print total bill using prices and cart = {"apple": 2, "mango": 3}.
cart = {"apple": 2, "mango": 3}
total_bill = 0
for item, qty in cart.items():
    total_bill += prices.get(item, 0) * qty
print(f"Total: Rs. {total_bill}")

# Q5: Word frequency (Medium) - Take a sentence as input and build a dictionary counting how many times each word appears.
sentence = input("Enter a sentence: ").strip().lower()
word_freq = {}
for word in sentence.split():
    word_freq[word] = word_freq.get(word, 0) + 1
print(f"Word frequency: {word_freq}")

# Q6: Phone book (Medium) - Build a menu-driven phone book (1 Add, 2 Search, 3 Delete, 4 Show all, 5 Exit) until user picks Exit.
phone_book = {}
while True:
    print("\nPhone Book Menu:")
    print("1. Add contact")
    print("2. Search contact")
    print("3. Delete contact")
    print("4. Show all")
    print("5. Exit")
    choice = input("Choose an option (1-5): ").strip()

    if choice == "1":
        name = input("Enter contact name: ").strip()
        phone = input("Enter phone number: ").strip()
        if name and phone:
            phone_book[name] = phone
            print(f"Contact '{name}' saved.")
        else:
            print("Name and phone number cannot be empty.")
    elif choice == "2":
        name = input("Enter name to search: ").strip()
        if name in phone_book:
            print(f"{name}: {phone_book[name]}")
        else:
            print("Contact not found.")
    elif choice == "3":
        name = input("Enter name to delete: ").strip()
        if name in phone_book:
            del phone_book[name]
            print(f"Contact '{name}' deleted.")
        else:
            print("Contact not found.")
    elif choice == "4":
        if not phone_book:
            print("Phone book is empty.")
        else:
            for name, phone in phone_book.items():
                print(f"{name}: {phone}")
    elif choice == "5":
        print("Exiting phone book.")
        break
    else:
        print("Invalid choice. Please select 1-5.")

# Q7: Invert a dictionary (Medium) - Swap keys and values of codes = {"PK": "Pakistan", "SA": "Saudi Arabia", "AE": "UAE"}.
codes = {"PK": "Pakistan", "SA": "Saudi Arabia", "AE": "UAE"}
inverted_codes = {}
for key, value in codes.items():
    inverted_codes[value] = key
print(f"Inverted codes: {inverted_codes}")

# Q8: Merge marks (Medium) - Merge term1 and term2 dictionaries, summing marks where a subject appears in both.
term1 = {"Math": 80, "English": 70}
term2 = {"Math": 90, "Science": 85}
merged_marks = dict(term1)
for subject, score in term2.items():
    merged_marks[subject] = merged_marks.get(subject, 0) + score
print(f"Merged marks: {merged_marks}")

# Q9: Nested dictionary (Hard) - Print each student's average, the student with highest average, and students scoring below 60 in any subject.
students = {
    "Ali": {"Math": 85, "English": 78, "Science": 92},
    "Sara": {"Math": 95, "English": 88, "Science": 90},
    "Usman": {"Math": 55, "English": 70, "Science": 65},
}

highest_avg = -1.0
top_student = ""
below_60 = []

for name, subjects in students.items():
    avg = sum(subjects.values()) / len(subjects)
    print(f"{name} average: {avg:.2f}")
    if avg > highest_avg:
        highest_avg = avg
        top_student = name
    for score in subjects.values():
        if score < 60:
            below_60.append(name)
            break

print(f"Highest average: {top_student} ({highest_avg:.2f})")
print(f"Students scoring below 60 in any subject: {below_60}")
