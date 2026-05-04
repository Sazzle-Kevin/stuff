# Sets: exercice
## Head
ex_num = 0

def next(ext):
    global ex_num
    ex_num += 1
    text = f"  Aufgabe {ex_num} - {ext}:  "
    print("\n\n\n")
    print(text.center(100, "="))
    print()

next("Create a Set")




# Aufgabe 1 - Create a Set:

fruits = {"banana", "apple", "cherry", "pineapple", "pear"}
print("\nCreate Set fruit: ", fruits)

next("Check Membership")




# Aufgabe 2 - Check Membership:

result_apple = "apple" in fruits
print("\nCheck for \"apple\" in fruits: ", result_apple)

# or

# print("\nCheck for \"apple\" in fruits: ", "apple" in fruits)

next("Add and Update Items")




# Aufgabe 3 - Add and Update Items:

fruits.add("tomato")
print("\nAdd \"tomato\" to fruits: ", fruits)

more_fruits = {"orange", "strawberry", "watermelon", "apple", "banana"}
fruits.update(more_fruits)
print("\nUpdate fruits with more_fruits: ", fruits)

next("Remove Items")




# Aufgabe 4 - Remove Items:

fruits.remove("tomato")
print("\nRemove \"tomato\": ", fruits)

# or
# print(fruits.remove("tomato"))

fruits.discard("stone")
print("\nDiscard \"stone\": ", fruits)
print("\nWurde \"stone\" aus dem Set entfernt?: ", fruits.discard("stone"))

fruits.pop()
print("\nPop fruit: ", fruits)

copy_fruits = fruits.copy()
copy_fruits.clear()
print("\nClear fruits Copy: ", copy_fruits)

next("Set Operations")




# Aufgabe 5 - Set Operations:

set_a = {"banana", "apple", "grapes", "mango", "peach"}
set_b = {"banana", "apple", "kiwi", "lemon", "dragon_fruit"}

print("\nUnion: ", set_a.union(set_b))
print("\nIntersection: ", set_a.intersection(set_b))
print("\nDifference: ", set_a.difference(set_b))
print("\nSymmetric Difference: ", set_a.symmetric_difference(set_b))

next("In-place Set Operations")




# Aufgabe 5 - In-place Set Operations:

set_a.difference_update(fruits)
print("\nDifference Update: ", set_a)

set_b.intersection_update(fruits)
print("\nIntersections Update: ", set_b)

set_a.update(set_b)
print("\nUpdate: ", set_a)

next("Relational Methods")




# Aufgabe 7 - Relational Methods:

small_set = {2, 4, 6}
large_set = {1, 2, 3, 4, 5, 6, 7, 8, 9}
extra_set = {18, 19}
print("\nsmall_set is Subset od large_set: ", small_set.issubset(large_set))
print("\nlarge_set is Superset of small_set: ", large_set.issuperset(small_set))
print("\nDisjoint - small_set and large_set: ", small_set.isdisjoint(large_set))
print("\nDisjoint - extra_set and large_set_ ", extra_set.isdisjoint(large_set))