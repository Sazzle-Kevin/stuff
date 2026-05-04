# Variables


name = "Bob"
age = 82
height = 1

print(name, age, height)
print(type(name), type(age), type(height))

age_str = str(age)

print(f"Hi, my name is {name} and i am {age_str} years old?")

global_message = "Wer bin ich?"

def test_global():
    global global_message 
    global_message = "Was bin ich?"

test_global()

print(global_message)