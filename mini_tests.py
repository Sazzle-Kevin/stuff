# Übungsplatz
print("\n" * 3)
####


# def print_result(result):
#     print(result)


# def result(a, b):
#     result = a + b
#     print_result(result)
#     return result


# result_a = result(1, 3)
# print("\n" * 3)


# # or


# def name_changes(name, *func):
#     for f in func:
#         changed_name = f(name)
#     return changed_name


# def upper_name(name):
#     return name.upper()


# def reverse_name(name):
#     return name[::-1]

# list_bobo = ["apfel", "kirsche", "banane", "drachenfrucht"]
# print(type(list_bobo))
# list_bobo2 = list_bobo[:-4:-1]
# print(list_bobo2)


# name = "Karl"
# name_finished = name_changes(name, upper_name, reverse_name)

# print(name_finished)

# other_name = "Bob"
# other_name_reversed = reverse_name(other_name)

# print(other_name_reversed)

# ####
# print("\n" * 3)

# print("Hi", end="")
# print("Friend", end="")
# print("Apfelkuchen")
# print("Regen", end="")
# print()

# list1 = [n for n in range(1, 5)]
# list2 = [n for n in range(4)]
# list3 = list1[::]
# list4 = []
# print(list1, "\n", list2)

# list3 = [x for x in list1]
# list4 = [y for y in list2]

# print(list3)
# print(list4)


# name = "Bob"
# age = 2
# herkunft = "Stadt"

# print(
#     "{0}, {1}, kommt aus {2}. {2} ist sehr schön für den {1} jährigen {0}.".format(
#         name, age, herkunft
#     )
# )

# print(
#     "{0}, {1}, kommt aus {2}. {2} ist sehr schön für den {1} jährigen {0}.".format(
#         *range(3)
#     )
# )

# print(
#     "{0}, {1}, kommt aus {100}. {100} ist sehr schön für den {1} jährigen {0}.".format(
#         *range(101)
#     )
# )


# sentence = "Warum ist das alles so teuer heutzugtage?"

# print(sentence.upper())
# print(sentence.lower())
# print(sentence.title())
# print(sentence.split(" "))
# print(sentence.split())


# print(10 % 3)
# num_ = 3
# zahl = 77
# x = zahl // num_
# print(x)
# back_to_zahl = x * num_ + zahl % num_
# print(back_to_zahl)


# zahl = -2.4
# print(int(zahl))
# # same as
# print(round(zahl // 1))

#### Mini Vending Machine ####


# while True:
#     items = {"zucker": 1.00, "mehl": 1.50, "pudding": 3.00}
#     money = 0
#     user_input = None
#     for i in items:
#         print(i, "=", f"{items[i]:.2f}", "€")
#     wahl = input("\nWas möchten Sie? ")
#     if wahl in items:
#         while True:
#             user_input = input(
#                 f'\n{wahl} kostet noch {(items[wahl] - money):.2f}€.\nBitte geben Sie hier Ihr Geld ein ("q" um Ihr Rückgeld rauszugeben): '
#             )
#             try:
#                 money += float(user_input)
#                 print(f"\nSie haben {float(user_input):.2f}€ eingeworfen.")
#             except:
#                 if user_input == "q":
#                     print(f"\nIhr Rückgeld: {money:.2f}€\n")
#                     break
#                 else:
#                     print("\nNicht gültige Eingabe. Bitte geben Sie einen Betrag ein.")
#             if money >= items[wahl]:
#                 print(
#                     f"\nDanke für Ihren Einkauf. Item: {wahl}. Rückgeld: {(money - items[wahl]):.2f}€. Tschüss."
#                 )
#             else:
#                 continue
#             break
#     else:
#         print(f"\n{wahl} nicht vorhanden. Bitte geben Sie ein gültiges Item ein.")


# print("I am {0} and I'm {1} years old.".format("Jorge", 34))

## Even numbers from 1 to 10

# numbers = [n for n in range(1, 10)]
# print(numbers)

# while True:
#     even_numbers = 0
#     for n in numbers:
#         if n % 2 == 0:
#             print(n)
#             even_numbers += 1
#     print(f"\nThere are {even_numbers} even numbers.")
#     break


# for n in range(1, 11):
#     pass


### Bubble Sort ###

# list = [3, 8, 4, 5, 9, 2, 6, 1, 7]


# def sort_list(list):
#     for el in range(len(list) - 1):
#         finished = True
#         for x in range(len(list) - el - 1):
#             if list[x] > list[x + 1]:
#                 finished = False
#                 memo_val = list[x]
#                 list[x] = list[x + 1]
#                 list[x + 1] = memo_val
#                 # or instead of memo_val                      ##
#                 # list[x], list[x + 1] = list[x + 1], list[x] ##
#         if finished == True:
#             break
#     return list


# sorted_list = sort_list(list)
# print(sorted_list)


### Selection Sort ###

# rdm_list = [2, 5, 6, 9, 4, 7, 1, 3, 8, 0.5, 1000]


# def selection_sort(list, pudding=None):
#     sorted_list = True
#     for x in range(len(list) - 1):
#         min_num = list[x]
#         for y in range(x, len(list)):
#             if list[y] < min_num:
#                 sorted_list = False
#                 # hold_num = min_num
#                 # min_num = list[y]
#                 # list[y] = hold_num
#                 ## or
#                 min_num, list[y] = list[y], min_num
#         list[x] = min_num
#         if sorted_list == True:
#             break
#     return list

# print(selection_sort(rdm_list))


## or


# rdm_list = [2, 5, 6, 9, 4, 7, 1, 3, 8, 0.5, 1000]


# def selection_sort(list):
#     sorted_list = True
#     for x in range(len(list) - 1):
#         temp_num = list[x]
#         for y in range(x + 1, len(list)):
#             if list[y] < list[x]:
#                 sorted_list = False
#                 temp_num = list[x]
#                 list[x] = list[y]
#                 list[y] = temp_num
#         if sorted_list == True:
#             break
#     return list


# print(selection_sort(rdm_list))


## or


# rdm_list = [2, 5, 6, 9, 4, 7, 1, 3, 8, 0.5, 1000]


# def selection_sort(list):
#     n = len(list) - 1
#     for x in range(n):
#         index_min = -1
#         for y in range(x, n):
#             if list[y] < list[index_min]:
#                 index_min = list.index(list[y])
#         if index_min != x:
#             temp_num = list[x]
#             list[x] = list[index_min]
#             list[index_min] = temp_num
#         ## or
#             # list[x], list[index_min] = list[index_min], list[x]
#     return list


# print(selection_sort(rdm_list))


### Insertion Sort ###


# rnd_list = [5, 4, 7, 8, 2, 1, 9, 3, 6]


# def insertion_sort(list):
#     for x in range(len(list) - 1):
#         for y in range(x + 1, 0, -1):
#             if list[y] < list[y - 1]:
#                 list[y - 1], list[y] = list[y], list[y - 1]
#                 # print(list)
#             else:
#                 break
#     return list


# print(insertion_sort(rnd_list))


### Insertion Sort von Christopher ###

# rnd_list = [5, 4, 7, 8, 2, 1, 9, 3, 6]


# def insertion_sort(arr):
#     for i in range(1, len(arr)):
#         j = i
#         while arr[j - 1] > arr[j] and j > 0:
#             arr[j - 1], arr[j] = arr[j], arr[j - 1]
#             j -= 1
#     return arr


# # insertion_sort(rnd_list)
# print(rnd_list)
# sorted_list = insertion_sort(rnd_list)
# print("", sorted_list, "\n", rnd_list)


### Weihnachtsbaum ###


# def tree(height):
#     for i in range(1, height + 1):
#         length = i * 2 - 1
#         print(("*" * length).center(height * 2 - 1))
#     print("*".center(length))


# tree(12)

## or


# def tree(height):
#     width = height * 2 - 1
#     if height == 0:
#         return 1
#     # print(("*" * (height * 2 - 1)).center(width))

#     print("*" * ((int(tree(height - 1))) * 2 - 1))


# tree(5)


### Quick Sort ###


# def quick_sort(list):
#     if len(list) <= 1:
#         return list
#     else:
#         pivot = list.pop()

#     items_greater = []
#     items_lower = []

#     for n in list:
#         if n > pivot:
#             items_greater.append(n)
#         else:
#             items_lower.append(n)

#     return quick_sort(items_lower) + [pivot] + quick_sort(items_greater)


# rndm_list = [4, 5, 3, 8, 6, 9, 1, 7, 2, 10]
# print(quick_sort(rndm_list))


## my try


# def quick_sort(list):
#     if len(list) <= 1:
#         return list
#     else:
#         pivot = list.pop()

#     bigger = []
#     smaller = []

#     for i in list:
#         if i < pivot:
#             smaller.append(i)
#         else:
#             bigger.append(i)

#     return quick_sort(smaller) + [pivot] + quick_sort(bigger)


# rndm_list = [4, 5, 3, 8, 6, 9, 1, 7, 2, 10]
# print(quick_sort(rndm_list))


## or merch two or more lists with quick sort

# list1 = [2, 6, 4, 9, 1]
# list2 = [6, 3, 5, 7, 8, 10]
# list3 = [2, 2, 2, 2, 7, 4, 9, 1]


# def quick_sort(list, *more_lists: list):
#     for i in more_lists:
#         for j in i:
#             if j not in list:
#                 list.append(j)

#     if len(list) <= 1:
#         return list
#     else:
#         pivot = list.pop()

#     smaller = []
#     bigger = []

#     for k in list:
#         if k < pivot:
#             smaller.append(k)
#         else:
#             bigger.append(k)

#     return quick_sort(smaller) + [pivot] + quick_sort(bigger)


# print(quick_sort(list1, list2, list3))
# Nicer dicer!


## mehr richtig?!?


# def quick_sort(list, left, right):
#     if left < right:
#         partition_pos = partition(list, left, right)
#         quick_sort(list, left, partition_pos - 1)
#         quick_sort(list, partition_pos + 1, right)
#     return list


# def partition(list, left, right):
#     smaller = left
#     bigger = right - 1
#     pivot = list[right]

#     while smaller < bigger:
#         while smaller < right and list[smaller] < pivot:
#             smaller += 1
#         while bigger > left and list[bigger] >= pivot:
#             bigger -= 1
#         if smaller < bigger:
#             list[smaller], list[bigger] = list[bigger], list[smaller]

#     if list[smaller] > pivot:
#         list[smaller], list[right] = list[right], list[smaller]

#     return smaller


# list1 = [22, 11, 88, 66, 55, 77, 33, 44]
# print(quick_sort(list1, 0, len(list1) - 1))


## or


# def quick_sort(list, left, right):
#     if left < right:
#         partition_pos = partition(list, left, right)
#         quick_sort(list, left, partition_pos - 1)
#         quick_sort(list, partition_pos + 1, right)


# def partition(list, left, right):
#     small = left
#     big = right
#     pivot = list[right]

#     while small < big:
#         while small < right and list[small] < pivot:
#             small += 1
#         while big > left and list[big] >= pivot:
#             big -= 1
#         if small < big:
#             list[small], list[big] = list[big], list[small]

#     if list[small] > pivot:
#         list[small], list[right] = list[right], list[small]

#     return small


# list = [2, 6, 3, 7, 9, 1000, 8, 4, 1, 5, 10]
# quick_sort(list, 0, len(list) - 1)
# print(list)


### Bubble Sort ###


# def bubble_sort(list):
#     done = True
#     for x in range(len(list) - 1):
#         for y in range(len(list) - 1):
#             if list[y + 1] < list[y]:
#                 done = False
#                 list[y], list[y + 1] = list[y + 1], list[y]
#         if done == True:
#             break
#     return list


# list_bubble = [3, 6, 4, 1, 8, 2, 9, 5, 10, 7]


# ### Selection Sort ###


# def selection_sort(list):
#     for x in range(len(list) - 1):
#         smallest_num = x
#         for y in range(x, len(list) - 1):
#             if list[y + 1] < list[smallest_num]:
#                 smallest_num = y + 1
#         if smallest_num != x:
#             list[smallest_num], list[x] = list[x], list[smallest_num]
#     return list


# list_select = [3, 5, 2, 6, 8, 10, 1, 4, 7, 9]


# ### Insertion Sort ###


# def insertion_sort(list):
#     for x in range(1, len(list)):
#         chosen_el = x
#         while chosen_el > 0 and list[chosen_el] < list[chosen_el - 1]:
#             list[chosen_el], list[chosen_el - 1] = list[chosen_el - 1], list[chosen_el]
#             chosen_el -= 1
#     return list


# list_insert = [9, 7, 1, 3, 5, 2, 10, 8, 4, 6]


### Quick Sort ###

## Unsauber


# def quick_sort(list, left, right):
#     if left < right:
#         pivot = list[right]
#         i = left
#         for j in range(left, right):
#             if list[j] < pivot:
#                 list[j], list[i] = list[i], list[j]
#                 i += 1
#         list[i], list[right] = list[right], list[i]
#         quick_sort(list, left, i - 1)
#         quick_sort(list, i + 1, right)
#         return list


## Sauber


# def quick_sort(list, left, right):
#     if left < right:
#         pivot_index = partition(list, left, right)
#         quick_sort(list, left, pivot_index - 1)
#         quick_sort(list, pivot_index + 1, right)

#     return list


# def partition(list, left, right):
#     pivot = list[right]
#     i = left
#     for x in range(left, right):
#         if list[x] < pivot:
#             list[x], list[i] = list[i], list[x]
#             i += 1
#     list[i], list[right] = list[right], list[i]
#     return i


# list_quick = [2, 5, 8, 1, 3, 6, 9, 4, 7, 10]


### Merge Sort ###

## Unsauber


# def merge_sort(list):

#     if len(list) <= 1:
#         return list

#     split = len(list) // 2
#     left = []
#     right = []
#     for i in range(len(list)):
#         if i < split:
#             left.append(list[i])
#         else:
#             right.append(list[i])

#     sorted_list = merge(merge_sort(left), merge_sort(right))

#     return sorted_list


# def merge(list_l, list_r):

#     result = []
#     x = 0
#     y = 0
#     while x < len(list_l) and y < len(list_r):
#         if list_l[x] < list_r[y]:
#             result.append(list_l[x])
#             x += 1
#         else:
#             result.append(list_r[y])
#             y += 1
#     if x == len(list_l):
#         result.extend(list_r[y:])
#     else:
#         result.extend(list_l[x:])

#     return result


## Sauber


# def merge_sort(list):

#     if len(list) <= 1:
#         return list

#     split = len(list) // 2
#     left = list[:split]
#     right = list[split:]

#     return merge(merge_sort(left), merge_sort(right))


# def merge(links, rechts):

#     x = 0
#     y = 0
#     sorted_list = []

#     while x < len(links) and y < len(rechts):
#         if links[x] < rechts[y]:
#             sorted_list.append(links[x])
#             x += 1
#         else:
#             sorted_list.append(rechts[y])
#             y += 1
#     if x == len(links):
#         sorted_list.extend(rechts[y:])
#     else:
#         sorted_list.extend(links[x:])

#     return sorted_list


# list_merge = [3, 5, 7, 8, 1, 10, 4, 6, 2, 9]


# print(bubble_sort(list_bubble))
# print(selection_sort(list_select))
# print(insertion_sort(list_insert))
# print(quick_sort(list_quick, 0, len(list_quick) - 1))
# print(merge_sort(list_merge))

# num = 1234


# class RomanNumerals:

#     def to_roman(val: int) -> str:

#         letters = []
#         letters.append((val // 1000) * "M")
#         val -= 1000 * (val // 1000)
#         letters.append((val // 900) * "CM")
#         val -= 900 * (val // 900)
#         letters.append((val // 500) * "D")
#         val -= 500 * (val // 500)
#         letters.append((val // 400) * "CD")
#         val -= 400 * (val // 400)
#         letters.append((val // 100) * "C")
#         val -= 100 * (val // 100)
#         letters.append((val // 90) * "XC")
#         val -= 90 * (val // 90)
#         letters.append((val // 50) * "L")
#         val -= 50 * (val // 50)
#         letters.append((val // 40) * "XL")
#         val -= 40 * (val // 40)
#         letters.append((val // 10) * "X")
#         val -= 10 * (val // 10)
#         letters.append((val // 9) * "IX")
#         val -= 9 * (val // 9)
#         letters.append((val // 5) * "V")
#         val -= 5 * (val // 5)
#         letters.append((val // 4) * "IV")
#         val -= 4 * (val // 4)
#         letters.append((val // 1) * "I")
#         val -= 1 * (val // 1)

#         return "".join(letters)

#     def from_roman(rn: str) -> int:

#         number = 0
#         letter_list = []
#         for i in range(len(rn)):
#             letter_list.append(rn[i])

#         umrechnung = {
#             "M": 1000,
#             "CM": 900,
#             "D": 500,
#             "CD": 400,
#             "C": 100,
#             "XC": 90,
#             "L": 50,
#             "XL": 40,
#             "X": 10,
#             "IX": 9,
#             "V": 5,
#             "IV": 4,
#             "I": 1,
#         }

#         counter = 0
#         while counter < len(letter_list) - 1:
#             if (
#                 letter_list[counter] != letter_list[-1]
#                 and umrechnung[letter_list[counter]]
#                 < umrechnung[letter_list[counter + 1]]
#             ):
#                 letter_list[counter] = letter_list[counter] + letter_list[counter + 1]
#                 del letter_list[counter + 1]
#                 counter = 0
#             else:
#                 counter += 1

#         for l in letter_list:
#             number += umrechnung[l]

#         return number


# print(RomanNumerals.from_roman("CMXCIX"))
# print(RomanNumerals.to_roman(num))


# nums = [3, 3]
# target = 6


# def indices(list, target):

#     dic = {}
#     for x in list:
#         if target - x in dic:
#             return [dic[target - x], list.index(x)]
#         else:
#             dic.update({x: list.index(x)})
#             print(dic)


# print(indices(nums, target))


# from collections import deque

# list = [1, 4, 3, 6, 2]
# queue = deque(list)
# print(queue)
# queue.pop()
# print(queue)

# mini_text = "Hallo du toller Hund."
# mini_text = mini_text.split()
# print(mini_text)
# mini_text2 = []
# for x in mini_text:
#     for y in x:
#         mini_text2.append(y)
# print(mini_text2)


### Recursion

### 1.

# Count 1

# def countup(n):

#     if n == 0:
#         print(n)
#         return n
#     countup(n - 1)
#     print(n)


# countup(100)

# print()

# # Count 2

# def countup2(n, i=0):

#     if i > n:
#         return

#     print(i)
#     countup2(n, i + 1)


# countup2(100)


# List 1


# def list_up(n):

#     if n == 0:
#         return [0]
#     n_list = list_up(n - 1)
#     n_list.append(n)
#     return n_list

# print(list_up(100))


# List 2


# def list_down(n):

#     if n == 0:
#         return [0]
#     return [n] + list_down(n - 1)

# print(list_down(100))


# List 3


# def list_up(n, i=0):

#     if i == n:
#         return [i]

#     return [i] + list_up(n, i + 1)


# print(list_up(100))


# List 4 (interessantes ergebnis)


# def list_down(n, i=0):
#     if i == n:
#         return i

#     return [list_down(n, i + 1)] + [i]


# print(list_down(100))


# List 5


# def list_down(n, i=0):
#     if i == n:
#         return [n - i]

#     return [n - i] + list_down(n, i + 1)


# print(list_down(100))

### 2.

# Beispiel


# def sum_n(n):

#     if n == 0:
#         return 0

#     return n + sum_n(n - 1)


# print(sum_n(10))


## Aufgabe

# 1. Try (Gerade Zahlen)


# def even_sum(n):

#     if n == 0:
#         return 0

#     return (n if n % 2 == 0 else 0) + even_sum(n - 1)


# # if n % 2 == 0:
# #     return n + even_sum(n - 1)
# # else:
# #     return even_sum(n - 1)

# print(even_sum(10))


# 1. Try (Ungerade Zahlen)


# def uneven_sum(n):

#     if n == 0:
#         return 0

#     if n % 2 != 0:
#         return n + uneven_sum(n - 1)
#     else:
#         return uneven_sum(n - 1)


# 2. try (Ungerade Zahlen)


# def uneven_sum(n):

#     if n == 0:
#         return 0

#     return (n if n % 2 != 0 else 0) + uneven_sum(n - 1)


# 3. Try (Ungerade + kein recursion)


# def uneven_sum(n):

#     return sum(i for i in range(1, n + 1) if i % 2 != 0)


# print(uneven_sum(10))


### 3.

## Beispiel


# def fact(n):
#     if n == 1:
#         return 1

#     return n * fact(n - 1)


# print(fact(5))

## Übung

# 1. Try


# def fact1(n):

#     if isinstance(n, int) and n >= 0:
#         if n == 1:
#             return 1
#         elif n == 0:
#             return 0
#         elif n > 0:
#             return n * fact1(n - 1)
#     else:
#         return "Pls enter a positive integer"


# print(fact1(10))


### 4.

## Beispiel


# def fibonacci(n):

#     if n <= 1:
#         return n
#     return fibonacci(n - 1) + fibonacci(n - 2)


# print(fibonacci(2))


## Übung

# 1. Try

# def fibo_list(n):

#     if n == 0:
#         return [0]
#     elif n == 1:
#         return [0, 1]

#     list = fibo_list(n - 1)
#     list.append(list[-1] + list[-2])

#     return list


# print(fibo_list(5))


### 5.

## Beispiel


# def reverse(s):

#     if s == "":
#         return ""

#     return s[-1] + reverse(s[:-1])


# print(reverse("Bananenbrot"))


# def rev_str(s):

#     if s == "":
#         return ""

#     return s[-1] + rev_str(s[:-1])


# print(rev_str("Piratenkönig"))

## Übung

# 1. Try (Unsauber)


# def rev_str(s):

#     if s == "":
#         return ""

#     return (s[-1] if s[-1] != " " else s[-2]) + rev_str(s[:-1])


# 2. Try (Clean)


# def rev_str(s):

#     if s == "":
#         return ""

#     if s[-1] == " ":
#         return rev_str(s[:-1])

#     return s[-1] + rev_str(s[:-1])


# print(rev_str("Ich habe Hunger!"))


### 6.

## Beispiel


# def count_char(s, c):
#     if s == "":
#         return 0
#     return (1 if s[0].lower() == c else 0) + count_char(s[1:], c)


# print(count_char("Ich habe wirklich noch immer Hunger!", "h"))


## Übung

# 1. Try


# def count_chars(s, dic=None):

#     if dic is None:
#         dic = {}
#     if s == "":
#         return dic

#     dic[s[0]] = dic.get(s[0], 0) + 1
#     return count_chars(s[1:], dic)


# print(count_chars("Endlich gibt es Suppe!!"))


# 2. Try


# def count_chars(s):

#     if s == "":
#         return {}

#     dic = count_chars(s[1:])
#     dic[s[0]] += 1
#     return dic


# print(count_chars("Bienen, Bahnen. Bummelbaum. Ich seh, ich sah, ich summ si saum!"))


### Random .get() Übungen

# dic = {"a": 12, "d": "Baum", "c": "Kuchen"}

# print(dic.get("b", "Banane"))


# dic = {"a": 2, "d": 16, "c": 1204}

# if "b" in dic:
#     print(dic["b"])
# else:
#     print("Banane")


# dic = {"a": 3, "d": 6, "c": 122}

# # entweder mit .get()
# print(dic.get("b", 1))
# # or
# try:
#     print(dic["b"])
# except KeyError:
#     print(1)


### Klassen Übungen

## 1. Beispiel ##


# class Haustier:

#     def __init__(self, name, alter):
#         self.name = name
#         self.alter = alter

#     def greet(self):
#         return f"Hi, ich bin {self.name} und ich bin {self.alter} Jahre alt!"


# hamster = Haustier(alter=5, name="Tiger")
# print(hamster.greet())

## Aufgabe

# Try 1


# class Animal:

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         return f"Hi, I am {self.name} and I am {self.age} years old"

#     def is_adult(self):
# return self.age >= 18
## or
# if self.age >= 18:
#     return "I am an adult"
# else:
#     return "I am no adult, pls dont tell mom"


# turtle = Animal("Turtok", 12)
# print(turtle.greet())
# print(turtle.is_adult())


## 2. Beispiel ##


# class Account:

#     def __init__(self, balance=0):
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount

#     def peek(self):
#         return self.balance

#     def withdraw(self, amount):
#         if self.balance >= amount:
#             self.balance -= amount
#             return self.balance
#         else:
#             return f"You just have {self.balance} money... bro."


# mr_kong = Account(50)
# mr_kong.deposit(50)
# print(mr_kong.peek())
# print(mr_kong.withdraw(120))


## Übung


# class Counter:

#     def __init__(self):
#         self.counter = 0

#     def inc(self):
#         self.counter += 1

#     def print(self):
#         print(self.counter)

#     def reset(self):
#         self.counter = 0


# counter = Counter()
# counter.print()
# counter.inc()
# counter.print()
# counter.reset()
# counter.print()


# string = "Heute ist es sehr warm"


# def count(s):

#     if s == "":
#         return {}

#     dic = count(s[:-1])
#     dic[s[-1]] = dic.get(s[-1], 0) + 1
#     return dic


# print(count(string))


# string = "Ein Haus hat vier Wände"
# dic = {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}


# def count(s, d=None):

#     if d == None:
#         d = {}
#     if s == "":
#         return d

#     try:
#         d[s.lower()[-1]] += 1
#     except KeyError:
#         1 == 2

#     return count(s[:-1], d)

# def count(s):

#     if s == "":
#         return {}

#     dic = count(s[:-1])
#     dic[s[-1]] = dic.get(s[-1], 0) + 1

#     return dic


# def count(s, d):

#     if s == "":
#         return d

#     d[s.lower()[-1]] = d.get(s.lower()[-1], 0) + 1

#     return count(s[:-1], d)


# print(count(string, dic))

# file_system = {"home": {"user": {"python": "ja"}}}
# such_wort = "python"


# def dateipfad(d, s):

#     for x in d:
#         if x == s:
#             return s

#         try:
#             pfad = dateipfad(d[x], s)
#         except:
#             return None
#         if pfad:
#             return x + "/" + pfad


# print(dateipfad(file_system, such_wort))


#### Maze Solver ####

# first_maze = [
#     "xxxxxxxxxxx",
#     "xx      xxx",
#     "x xx xxxxxx",
#     "x xx xxx xx",
#     "         xx",
#     "xxxxxxx xxx",
#     "xxxxxxx xxx",
#     "xx        x",
# ]

# start = {"x": 7, "y": 1}
# end = {"x": 9, "y": 7}
# wall = "x"


# def maze_solver(maze, start, end, wall, visited=None):

#     x, y = start["x"], start["y"]

#     if start == end:
#         return [end]

#     if visited == None:
#         visited = []

#     visited.append(start)

#     if y < 0 or x < 0 or y >= len(maze) or x >= len(maze[y]) or maze[y][x] == wall:
#         return None

#     directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]

#     for d in directions:
#         new_start = {"x": x + d[0], "y": y + d[1]}

#         if new_start in visited:
#             continue
#         else:
#             pfad = maze_solver(maze, new_start, end, wall, visited)
#         if pfad:
#             return [start] + pfad


# print(maze_solver(first_maze, start, end, wall))


# def permutations(s, l=None):

#     if l == None:
#         l = []

#     if t == len(s):
#         return [t]

#     for x in s:
#         permutations(s, l)


# print(permutations("ab"))


# def solve(a, b):

#     if a == 0 or b == 0:
#         return [a, b]

#     if a >= 2 * b:
#         a -= 2 * b
#         solve(a, b)


#     if b >= 2 * a:
#         b = b - 2 * a
#         solve(a, b)

#     return [a, b]


# print(solve(22, 5))


# file_system = {"home": {"user": {"desktop": {"projects": {"python": {}}}}}}


# def find_path(d, target):

#     if not d:
#         return ""

#     for x in d:
#         if x == target:
#             return target
#         path = find_path(d[x], target)
#         if path:
#             return x + "/" + path


# print(find_path(file_system, "python"))


# s = "12345"


# def sum_digits(s):

#         if s == "":
#             return 0

#         return int(s[0]) + sum_digits(s[1:])


# print(sum_digits(s))


# text = "Hallo du kleiner Großer"


# def reverse_text(s):

#     if s == "":
#         return ""

#     return s[-1] + reverse_text(s[:-1])


# print(reverse_text(text))

s1 = "aabb"


def permutations(s, list=None, text=None):

    if list == None:
        list = []

    if text == None:
        text = ""

    if s == "":
        if text not in list:
            list.append(text)
            return ""

    for x in range(len(s)):
        text = text + s[x]
        permutations(s[:x] + s[x + 1 :], list, text)
        text = text[:-1]

    return list


print(permutations(s1))
