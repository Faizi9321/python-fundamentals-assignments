# ==============================================================================
# Assignment 2: Lists (10 Questions)
# Covers: Creating, indexing, slicing, list methods, and looping over lists.
# ==============================================================================

# Q1: Basic operations (Easy) - Create a list of 5 fruits, print first and last, append 'mango', insert 'apple' at index 1, then print final list and length.
fruits = ["banana", "orange", "grapes", "kiwi", "peach"]
print(f"First fruit: {fruits[0]}, Last fruit: {fruits[-1]}")
fruits.append("mango")
fruits.insert(1, "apple")
print(f"Final list: {fruits}, Length: {len(fruits)}")

# Q2: Sum and average (Easy) - Given marks = [78, 85, 62, 90, 71], print total, average (2 decimal places), highest, and lowest mark.
marks = [78, 85, 62, 90, 71]
total_marks = sum(marks)
average_marks = total_marks / len(marks)
highest_mark = max(marks)
lowest_mark = min(marks)
print(
    f"Total: {total_marks}, Average: {average_marks:.2f}, "
    f"Highest: {highest_mark}, Lowest: {lowest_mark}"
)

# Q3: Even and odd split (Easy) - Given nums = [12, 7, 33, 40, 18, 5, 21], create separate even and odd lists and print both.
nums = [12, 7, 33, 40, 18, 5, 21]
evens = []
odds = []
for n in nums:
    if n % 2 == 0:
        evens.append(n)
    else:
        odds.append(n)
print(f"Even: {evens}")
print(f"Odd: {odds}")

# Q4: Manual reverse (Medium) - Reverse [1, 2, 3, 4, 5] using a loop without reverse() or [::-1].
original_list = [1, 2, 3, 4, 5]
reversed_list = []
for item in original_list:
    reversed_list.insert(0, item)
print(f"Reversed list: {reversed_list}")

# Q5: Remove duplicates (Medium) - Given items = [3, 5, 3, 8, 5, 9, 1, 8], build a new list without duplicates while keeping original order.
items = [3, 5, 3, 8, 5, 9, 1, 8]
unique_items = []
for item in items:
    if item not in unique_items:
        unique_items.append(item)
print(f"Unique items: {unique_items}")

# Q6: Second largest (Medium) - Find the second largest number in [45, 12, 89, 67, 89, 23] without using sort().
numbers = [45, 12, 89, 67, 89, 23]
largest = None
second_largest = None
for n in numbers:
    if largest is None or n > largest:
        second_largest = largest
        largest = n
    elif n != largest and (second_largest is None or n > second_largest):
        second_largest = n
print(f"Second largest: {second_largest}")

# Q7: Shopping list (Medium) - Keep taking item names as input until user types 'done', then print items numbered.
shopping_list = []
while True:
    item = input("Enter item (type 'done' to finish): ").strip()
    if item.lower() == "done":
        break
    if item:
        shopping_list.append(item)

if shopping_list:
    numbered_items = []
    for i, item in enumerate(shopping_list, start=1):
        numbered_items.append(f"{i}. {item}")
    print(f"Shopping list: {', '.join(numbered_items)}")
else:
    print("Shopping list is empty.")

# Q8: Common elements (Medium) - Given a = [1, 2, 3, 4, 5] and b = [4, 5, 6, 7], print a list of elements found in both.
a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7]
common = []
for element in a:
    if element in b and element not in common:
        common.append(element)
print(f"Common elements: {common}")

# Q9: List comprehension (Medium) - Using list comprehensions only: squares of 1-10, numbers 1-50 divisible by 7, and uppercase of ["ali", "sara", "ahmed"].
squares = [x ** 2 for x in range(1, 11)]
divisible_by_7 = [x for x in range(1, 51) if x % 7 == 0]
uppercase_names = [name.upper() for name in ["ali", "sara", "ahmed"]]
print(f"Squares: {squares}")
print(f"Divisible by 7: {divisible_by_7}")
print(f"Uppercase: {uppercase_names}")

# Q10: Nested list (Hard) - Print each student's name and marks, then print the topper and class average.
students = [["Ali", 85], ["Sara", 92], ["Usman", 78], ["Ayesha", 95]]
total_class_marks = 0
topper_name = students[0][0]
topper_marks = students[0][1]

for name, score in students:
    print(f"{name}: {score}")
    total_class_marks += score
    if score > topper_marks:
        topper_marks = score
        topper_name = name

class_average = total_class_marks / len(students)
print(f"Topper: {topper_name} ({topper_marks}), Class average: {class_average:.1f}")
