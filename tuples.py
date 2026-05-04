# Tuples: exercises
## Head
num_ex = 0

def next_ex(t):
    global num_ex
    num_ex += 1
    text = f" Aufgabe {num_ex} - {t}: "
    print()
    print()
    print()
    print(text.center(100, "="))
    print()


next_ex("Create a Tuple")




# Aufgabe 1 - Create a Tuple:

my_tuple = ("cherry", 5, "bread", 5, "banana")


next_ex("Print the Tuple")




# Aufgabe 2 - Print the Tuple:

print(my_tuple)


next_ex("Access Tuple Items")




# Aufgabe 3 - Access Tuple Items:

print(my_tuple[0])
print(my_tuple[-1])


next_ex("Slice the Tuple")




# Aufgabe 4 - Slice the Tuple:

print(my_tuple[1:4])
print(my_tuple[:3])
print(my_tuple[2:])


next_ex("Check if an Item Exists")




# Aufgabe 5 - Check if an Item Exists:

print("apple" in my_tuple, "banana" in my_tuple)

# or

# banana_in_tuple = "banana" in my_tuple
# print(banana_in_tuple)


next_ex("Count and Index")




# Aufgabe 6 - Count and Index:

print(my_tuple.count(5))
print(my_tuple.index(5))


next_ex("Packing and Unpacking")




# aufgabe 7 - Packing and Unpacking:

(my_fruit1, my_number1, my_bread_1, my_number2, my_fruit2) = my_tuple
print(my_fruit2)
print(my_tuple)

num_tuple = (2, 4, 6, 8, 12000)
(my_tup_num1, my_tup_num2, *my_tup_num_rest, my_tup_num3) = num_tuple
print(my_tup_num1, my_tup_num_rest, my_tup_num3)

my_tup_num_rest.remove(8)
print(my_tup_num_rest)


next_ex("Joining Tuples")




# Aufgabe 8 - Joining Tuples:

another_tuple = (1, 2, 3)
all_tuple = my_tuple + another_tuple * 2
print(all_tuple)

# or

# all_tuple = my_tuple + another_tuple
# double_tuble = all_tuple * 2
# print(double_tuble)
