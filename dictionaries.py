## Dictionaries: exercises
### Head

ex_num = 0
top_abstand = "\n" * 7


def bot_abstand(n):
    print("\n" * n)


def next(ext):
    global ex_num
    ex_num += 1
    text = f"   Aufgabe {ex_num} - {ext}:   "
    print(top_abstand, text.center(120, "="))
    bot_abstand(1)


next("Create and Print a Dictionary")


## Aufgabe 1 - Create and Print a Dictionary:

# Create dictionary:
person = {
    "name": "Bob",
    "age": 90,
    "city": "Berlin",
    "hobbies": ["knitting", "sleeping", "partying"],
}

# Print dictionary:
print("\nPerson: ", person)

next("Access Dictionary Elements")


## Aufgabe 2 - Access Dictionary Elements:

# Print "name":
print("\nName: ", person["name"])

# Retrieve value "email" safely using get():
print(
    "\nEmail: ",
    person.get("email", f"{person["name"]} does not have an email. Or an internet."),
)

# Print all keys, values, items:
print("\n", person.keys())
print("\n", person.values())
print("\n", person.items())

next("Check for Key Existence")


## Aufgabe 3 - Check for Key Existence:

# Check "age" using in:
if "age" in person:
    print(f"{person["name"]} hat ein Alter. Er ist {person["age"]}")
else:
    print(f"{person["name"]} hat... kein Alter?")
# print("\nAge in dic: ", "age" in person)

next("Change and Update Dictionary Elements")


## Aufgabe 4 - Change and Update Dictionary Elements:


# Update "city":
print("\n\tdic: ", person)
person.update({"city": "Hamburg", "fav_col": "blue"})
print("Updated dic: ", person)

next("Add New Items to the Dictionary")


## Aufgabe 5 - Add New Items to the Dictionary:

# Add key-value pair:
person["country"] = "germany"
person.update({"awake": True})
print("\nPerson: ", person)

next("Remove Items from the Dictionary")


## Aufgabe 6 - Remove Items from the Dictionary:

# Use pop() for "age":
removed_age = person.pop("age")
print("\nRemoved Age: ", removed_age)
# print(person)

# Use popitem():
last_item = person.popitem()
print("\nLast Item: ", last_item)

# Use del:
print("\nPerson m. fav.: ", person)
del person["fav_col"]
print("Person o. fav.: ", person)

# Clear dic:
person.clear()
print("\nPerson: ", person)

next("Copy a Dictionary")


## Aufgabe 7 - Copy a Dictionary

# Copy dic:
person_copy_1 = person.copy()  # Copy method
person_copy_2 = dict(person)  # dict Constructor
person.update(
    {
        "name": "Bob",
        "age": 90,
        "city": "Berlin",
        "hobbies": ["knitting", "sleeping", "partying"],
    }
)
print("\nPerson: ", person)
print("PersonCopy1: ", person_copy_1)
print("PersonCopy2: ", person_copy_2)

# Some more changes:
person_copy_1 = person.copy()
person_copy_2 = person.copy()
person["name"] = "Anderer Bob"
person["hobbies"].append("waking up")
print("\nPerson: ", person)
print("PersonCopy1: ", person_copy_1)
print("PersonCopy2: ", person_copy_2)

next("Using setdefault()")


## Aufgabe 8 - Using setdefault():

# Use setdefault():
# gebiss_marke = person.setdefault("gebiss_marke", "GutUndGünstig")
# print("\nGebiss Marke: ", gebiss_marke)
print("\nName: ", person.setdefault("name", "Peter"))
print("Gebiss Marke: ", person.setdefault("gebiss_marke", "GutUndGünstig"))
print("\nPerson :", person)

bot_abstand(7)
