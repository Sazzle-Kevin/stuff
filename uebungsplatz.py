word = "banana"
drow = "".join(reversed(word))
print('\n"".join(reversed(word): ', drow)

n_list = [1, 2, 3, 4, 5]
tsil_n1 = [n for n in reversed(n_list)]
tsil_n2 = n_list[::-1]
tsil_n3 = list(reversed(n_list))


print("\nn_list: ", n_list)
print("tsil_n1: ", tsil_n1)
print("tsil_n2: ", tsil_n2)
print("tsil_n3: ", tsil_n3)


print("\n" * 6)


list1 = [1, 2, 3]
list2 = list1
list3 = list1[::1]

print("\n", list1, "\n", list2, "\n", list3)

list4 = ["pudding", "knife", "sock"]
string0 = "Hallo, warum ist es heute nur so wunderschön junger ?"

list_list1 = list(list1)
list_list2 = list(list4)
list_list3 = list(string0)
list_split = string0.split()

print("\n", list_list1, "\n", list_list2, "\n", list_list3, "\n", list_split)


for s in list_split:
    longest_word_number = 0
    longest_word = ""
    if len(s) > longest_word_number:
        longest_word_number = len(s)
        longest_word = s

print(
    f"\nDas längste Wort in der Liste ist {longest_word} mit {longest_word_number} Buchstaben."
)


list1.append(4)
