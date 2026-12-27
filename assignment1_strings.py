# ==============================================================================
# Assignment 1: Strings (10 Questions)
# Covers: Indexing, slicing, string methods, loops over characters, and f-strings.
# ==============================================================================

# Q1: Full name formatter (Easy) - Take a first name and last name as input and print the full name in title case.
first_name = input("Enter first name: ").strip()
last_name = input("Enter last name: ").strip()
full_name = f"{first_name} {last_name}".strip().title()
print(f"Full Name: {full_name}")

# Q2: Character count (Easy) - Take a sentence as input and print its total length, and its length without spaces.
sentence = input("Enter a sentence: ")
total_length = len(sentence)
length_without_spaces = len(sentence.replace(" ", ""))
print(f"Total: {total_length}, Without spaces: {length_without_spaces}")

# Q3: Slicing practice (Easy) - Given text = "Saylani Mass IT Training", print first 7 chars, last 8 chars, and reversed string using slicing.
text = "Saylani Mass IT Training"
print(f"First 7: {text[:7]}")
print(f"Last 8: {text[-8:]}")
print(f"Reversed: {text[::-1]}")

# Q4: Vowel counter (Medium) - Take a word as input and count how many vowels (a, e, i, o, u) it has (case-insensitive).
word = input("Enter a word: ")
vowels = "aeiou"
vowel_count = 0
for ch in word.lower():
    if ch in vowels:
        vowel_count += 1
print(f"Vowels: {vowel_count}")

# Q5: Palindrome check (Medium) - Take a word as input and print whether it is a palindrome (ignore case).
palindrome_word = input("Enter a word to check palindrome: ").strip()
cleaned_word = palindrome_word.lower()
if cleaned_word == cleaned_word[::-1]:
    print(f"{palindrome_word} is a palindrome")
else:
    print(f"{palindrome_word} is not a palindrome")

# Q6: Word counter (Medium) - Take a sentence as input and print how many words it contains, and the longest word.
sentence_for_words = input("Enter a sentence: ").strip()
words = sentence_for_words.split()
longest_word = ""
for w in words:
    if len(w) > len(longest_word):
        longest_word = w
print(f"Words: {len(words)}, Longest: {longest_word}")

# Q7: Replace and clean (Easy) - Given msg = " I love Java. Java is great! ", remove extra spaces at both ends and replace every Java with Python.
msg = " I love Java. Java is great! "
cleaned_msg = msg.strip().replace("Java", "Python")
print(f"Cleaned message: {cleaned_msg}")

# Q8: Email username (Medium) - Take an email as input and print username (before @) and domain (after @) using find() and slicing (no split()).
email = input("Enter an email address: ").strip()
at_index = email.find("@")
if at_index == -1:
    print("Invalid email: missing '@'")
else:
    username = email[:at_index]
    domain = email[at_index + 1:]
    print(f"Username: {username}, Domain: {domain}")

# Q9: Password strength (Hard) - Take a password as input; print Strong if >= 8 chars with upper, lower, and digit, else Weak with reason.
password = input("Enter a password: ")
has_upper = False
has_lower = False
has_digit = False

for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.islower():
        has_lower = True
    elif ch.isdigit():
        has_digit = True

reasons = []
if len(password) < 8:
    reasons.append("must be at least 8 characters")
if not has_upper:
    reasons.append("no uppercase letter")
if not has_lower:
    reasons.append("no lowercase letter")
if not has_digit:
    reasons.append("no digit")

if not reasons:
    print("Strong")
else:
    print(f"Weak: {', '.join(reasons)}")

# Q10: Character frequency (Hard) - Take a word as input and print how many times each character appears without printing any character twice.
freq_word = input("Enter a word for character frequency: ")
seen = ""
result = ""
for ch in freq_word:
    if ch not in seen:
        seen += ch
        if result != "":
            result += ", "
        result += f"{ch}: {freq_word.count(ch)}"
print(f"Character frequency: {result}")
