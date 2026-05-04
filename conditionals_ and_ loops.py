### Conditionals and Loops
#### Ternary operator (was das?)
#### pattern matching (was das?)
## Head

import random

ex_num = 0


def abstand(n):
    print("\n" * n)


def n_ex(t):
    global ex_num
    ex_num += 1
    text = f"   Aufgabe {ex_num} - {t}:   "
    abstand(6)
    print(text.center(90, "="))
    abstand(0)


n_ex("Basic if Condition")


## Aufgabe 1 - Basic if Condition:

# Check if number is positive, negative, or zero:
rdm_num = random.randint(-3, 3)

if rdm_num > 0:
    print(f"\nDie Zahl {rdm_num} ist positiv.")
elif rdm_num < 0:
    print(f"\nDie Zahl {rdm_num} ist negativ,")
else:
    print("\nDie Zahl ist genau 0.")

n_ex("Grade Calculator")


## Aufgabe 2 - Grade Calculator:

# Grade based on Score:
print("\n1. Versuch:")
# rdm_score = random.randint(0, 100)
# grade = ""


# def score_cut(n):
#     return int(100 * (n / 6))


# if rdm_score == score_cut(6):
#     grade = "A+"
# elif rdm_score >= score_cut(5):
#     grade = "A"
# elif rdm_score >= score_cut(4):
#     grade = "B"
# elif rdm_score >= score_cut(3):
#     grade = "C"
# elif rdm_score >= score_cut(2):
#     grade = "D"
# elif rdm_score >= score_cut(1):
#     grade = "E"
# else:
#     grade = "F"

# print(f"{grade} - You got {rdm_score} out of 100 points.")


# or

# print("\n2. Versuch:")
rdm_score = random.randint(0, 100)
possible_grades = ["A", "B", "C", "D", "E", "F"]
grade = ""
cut_list = [100]
cut = 6

while cut_list[-1] > 0:
    cut_list.append(int((cut_list[-1] - cut_list[-1] / cut)))
    cut -= 1

print(f"Zahlen in cut_list: {cut_list}")

for n in cut_list:
    if rdm_score == 100:
        grade = "A+! YOU DID IT"
    elif rdm_score < n:
        grade = possible_grades[0]
        possible_grades.pop(0)
    else:
        break

print(f"{rdm_score} out of 100: {grade}!")


n_ex("Ternary Operator Practice")


## Aufgabe 3 - Ternary Operator Practice:

# Use ternary operator:
age = random.randint(0, 35)
status = "minor"

status = "adult" if age >= 18 else "minor"
if age >= 18:
    status = "adult"
# else:
#     if age == 0:
#         status = "bald geboren"

print(f"\nDie Person ist {age} Jahre alt, also zählt sie zu {status}.")

n_ex("For Loop over a List")


## Aufgabe 4 - For Loop over a list:

# For Loop - print vehicles:
vehicles = ["car", "bike", "boat", "tank", "skateboard"]

for x in vehicles:
    if x is not vehicles[-1]:
        print(f"\n{x} - what a great vehicle. Only the following can top it:")
    else:
        print(f"\nAnd here it is. The no.1 of all the vehicles. It's the {x}!")

n_ex("For Loop with Conditions")


## Aufgabe 5 - For Loop with Conditions:

# For Loop - print even numbers:
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("\n1. Versuch:\n")
for n in range(2, 11, 2):
    print(n)

# or

print("\n2. Versuch:\n")
for n in range(1, 11):
    if int(n / 2) * 2 == n:
        print(n)

# or

print("\n3. Versuch::\n")
for n in numbers:
    if n / 2 in numbers:
        print(n)


# or

print("\n4. Versuch:\n")
for n in numbers:
    if n % 2 != 0:
        continue
    print(n)


n_ex("While Loop Summation")


## Aufgabe 6 - While Loop Summation:

# Sum numbers from 1 to 100 with while:

print("\n2. Versuch")
hun_numbers = []
sum = 0

for n in range(1, 101):
    hun_numbers.append(n)
print("\n1 - 100 Liste:\n", hun_numbers)

while n in hun_numbers:
    sum += hun_numbers[0]
    hun_numbers.pop(0)
print("\nSumme: ", sum)


print("\n1. Versuch:")
hun_numbers = list(range(1, 101))
sum = 0
print("\n1 - 100 Liste:\n", hun_numbers)

for n in hun_numbers:
    sum += n
print("\n", sum)

print("task 6")
start = 0
sum = 0

while start <= 100:
    sum += start
    start += 1

print(sum)


n_ex("Break out of a Loop")


## Aufgabe 7 - Break out of a Loop:

# Break out list - Trigger: +5 letter word:
# Versuch 1:
print("\n1. Versuch:")
word_list = [
    "apple",
    "boat",
    "five",
    "5",
    "banana",
    "loop",
    "break",
    "out",
    "pineapple",
]
letter_count = 0

for word in word_list:
    letter_count = 0
    for char in word:
        letter_count += 1
        if letter_count > 5:
            print(
                "\nDas erste Wort mit über fünf Buchstan in unserer Liste ist: ", word
            )
            break
    if letter_count > 5:
        break


# Versuch 2:
print("\n2. Versuch:\n")
word_list = [
    "apple",
    "boat",
    "five",
    "5",
    "banana",
    "loop",
    "break",
    "out",
    "pineapple",
]

for word in word_list:
    if len(word) > 5:
        print("\nDas erste Wort mit über fünf Buchstaben ist: ", word)
        break


n_ex("Nested Loops")

## Aufgabe 8 - Nested Loops:

# All possible combinations of persons and pets:
# 1. Versuch:
print("\n1. Versuch:")
people = ["Bob", "Lukas", "Tina"]
pets = ["cat", "dog", "monkey"]
pairs = []

for x in people:
    for y in pets:
        # print(f"{x} has a {y}")
        print(f"{x} has a {y}")


# 2. Versuch:
print("\n2. Versuch:\n")

people = ["Bob", "Lukas", "Tina"]
pets = ["cat", "dog", "monkey"]
pairs = [f"{x} has a {y}!" for x in people for y in pets]

print("\nPairs:\n", pairs)


n_ex("Loop with Else Clause")


## Aufgabe 9 - Loop with Else Clause:

# Use for loop for value; if found, break loop.
# Otherwise, after loop finish, else for "not found":

val_list = [n for n in range(1, 5)]
print("\nList: ", val_list)
specific_value = random.randint(1, 6)
print(f"\nSearching for: ", specific_value)

for n in val_list:
    if specific_value == n:
        print(f"\nSuccess! {specific_value} is in the list!")
        break
else:
    print(f"\n Value {specific_value} not found in list.")


n_ex("Pass Statement Usage")


## Aufgabe 10 - Pass Statement Usage:

# Create empty loop over list of items with pass:
item_list = ["apple", "banana", "house"]
for item in item_list:
    pass

n_ex("Pattern matching")


## Aufgabe 11 - Pattern matching:

fruits = ["banana", "apple", "cherry"]
veggies = ["salat", "carrot", "broccoli"]
meats = ["beef", "pork", "chicken"]
item = random.choice(["pork", "carrot", "apple"])

match item:
    case _ if item in fruits:
        print(f"\n{item} is in fruits!")
    case _ if item in veggies:
        print(f"\n{item} is in veggies!")
    case _ if item in meats:
        print(f"\n{item} is in meats!")


abstand(6)
