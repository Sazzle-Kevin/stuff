# List: exercises


# 1. Create and Print a List:
list = ["banana", 5, "car", "python", 87.5]
print(list)

print(" ")


# 2. Access Elements by Index and Negative Index:
# print(list[0])
# print(list[-1])
print(list[0],list[-1])

print(" ")


# 3. Slice a List:
print(list[: 2], list[2:])

print(" ")


# 4. Check if an Item Exists:
print("python" in list)
# or
python_list_check = "python" in list
print(python_list_check)

print(" ")


# 5. Add Items:
list.append("Pikachu")
list.insert(2, "blau")
print(list)

print(" ")


# 6. Change Items:
list[-1] = "Glumanda"
pudding_list = ["pudding", "auch_pudding"]
list[0:3] = pudding_list, pudding_list[1], "rot"
print(list)

print(" ")


# 7. Remove Items:
list.remove(pudding_list)
list.pop(0)
empty_list = [1, 2, "e"]
print(list, empty_list)
empty_list.clear()
print(empty_list)

print(" ")


# 8. Copy a List:
# copy_list = list.copy()
# or
copy_list = list[::]
print(list, copy_list, list is copy_list)
list[0] = "gelb"
list.append("gelb")
list.pop(-3)
print(list, copy_list)

print(" ")


# 9. Concatenate and Extend:
a_list = ["a"]
b_list = ["b"]
abc_list = a_list + b_list
print(abc_list)
c_list = ["c", "A", "B", "C"]
abc_list.extend(c_list)
print(abc_list)

print(" ")


# 10. Sort and Reverse:
abc_list.sort(reverse = True)
print(abc_list)
# or
# abc_list.sort()
# print(abc_list)
# abc_list.reverse()
# print(abc_list)
num_list = [1, 5, 4, 12, 10]
sort_num_list = sorted(num_list)
print(num_list, sort_num_list)

print(" ")


# 11. Count and Index:
print(list)
print(list.count("gelb"))
print(list.index("gelb"))

print(" ")


# 12. List Comprehension:
double = [x + "_" + y for x in list for y in list if (x != "gelb" and y != "gelb") and x != y]
print(double)



# farbe = "gelb"
# if farbe in list:
#     print(f"Lets go, we got {farbe}!")