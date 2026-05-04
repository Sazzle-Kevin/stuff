# Strings

# 1. Creat Strings:
# First name # last name
first_name = "Bob"
last_name = "Beispielmann"
bio = """Ich mag blaue Socken.
Und Python."""

# 2. Access Characters and Slice Strings:
# First character in "first_name" and last character in "last_name"
print(first_name[0])
print(last_name[-1])
print(bio[:10])

# 3. Loop Through a String:
# "For" loop for each character in "first_name"
for char in first_name:
    print(char)

# 4. String Length:
# Print "bio" length
print(len(bio))

# 5. Check Substrings:
# Check for "Python" and for not "Java" in "bio" and print each
print("Python" in bio)
print("Java" not in bio)

# 6. Modify Strings:
# upper "first_name", lower "last_name", remove extra spaces from "bio" and replace any "Python" with "coding", split "bio" into list of words and print
first_name = first_name.upper()
last_name = last_name.lower()
bio.strip()
bio = bio.replace("Python", "Coding")
print(bio)

# 7. Concatenate Strings:
full_name = f"{first_name} {last_name}"
print(full_name)

# 8. String Formatting:
print(f"Hello, my name is {full_name} and I love Python!")
print("My full name is {name} and I am {age} years old.".format(name = full_name, age = 12))
print("My full name is {} and I am {} years old.".format("Bob Bubo", 12))

# 9. Escape Characters:
double_string = "He said, \"Python is great!\""
print(double_string)

# 10.
print("{space}bio{space}".format(space = 25 * " "))
# or
#print(str((50 - int(len(bio))) * " ").center(bio))
# Versuch 3
print(bio.center(50, "-"))