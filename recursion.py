#### Recursion Übungsaufgaben ####

# Jedes Problem soll vorrangig rekursiv gelöst werden, auch wenn ein Loop manchmal die bessere Wahl wäre. D.h. jede Lösung muss mind. einmal eine Funktion beinhalten, die sich selbst aufruft. Loops sind nicht strikt verboten.

# Denkt über folgende Elemente einer Rekursion nach:
# base case, pre-condition, recursive call, post-condition


print("Aufgabe 1 - Countdown")


# Countdown: Schreibe eine Function, die die Zahlen von n bis 1 ausgibt und am Ende "Liftoff" druckt.
def countdown(n):
    if n <= 0:
        print("Liftoff")
        return
    print(n)
    countdown(n - 1)


countdown(10)

print("\nAufgabe 2 - Summe")


# Summe: Erstelle eine Funktion, die die Summe aller Zahlen von 1 bis n berechnet.
def summe(n):
    return 1 if n == 1 else n + summe(n - 1)


print(summe(5))

print("\nAufgabe 3 - Fakultät")


# Fakultät: Erstelle eine Funktion, die die Faktultät einer Zahl ausrechnet.
def factorial(n):
    return 0 if n <= 0 else 1 if n == 1 else n * factorial(n - 1)


print(factorial(5))


print("\nAufgabe 4 - String umkehren")


# String umkehren: Erstelle eine Funktion, die einen String umdreht: "hello" -> "olleh"
def reverse_string(string):
    return "" if string == "" else string[-1] + reverse_string(string[:-1])


print(reverse_string("hello"))

print("\nAufgabe 5 - Fibonacci")


# Fibonacci: Schreibe eine Funktion, um die n-te Fibonaccizahl zu finden.
def fibonacci(n):
    return 0 if n <= 0 else 1 if n == 1 else fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(10))

print("\nAufgabe 6 - Summe einer Liste")


# Summe einer Liste: Schreibe eine Funktion, die alle Elemente in einer Liste summiert.
def sum_list(items):
    return 0 if items == [] else items[0] + sum_list(items[1:])


print(sum_list([1, 2, 5, 7, 2010]))
print("\nAufgabe 7 - Palindrom")


# Palindrom: Erstelle eine Funktion, die überprüft, ob ein Wort ein Palindrom ist: True: level, racecar, radar || False: hello, ship, fish
def is_palindrome(string):
    # return string == string[::-1]
    # return all(string[x] == string[-1 - x] for x in range(len(string)))
    return (
        True
        if string == ""
        else is_palindrome(string[1:-1]) if string[0] == string[-1] else False
    )


print(is_palindrome("racecar"))
print(is_palindrome("hello"))


print("\nAufgabe 8 - Spiegeldrucker")
# Spiegeldrucker: Erstelle eine Funktion, die von n herabzählt und anschließend wieder zu n hochzählt:
# 3 -> 3,2,1,2,3
# 5 -> 5,4,3,2,1,2,3,4,5


def mirror_printer(n):
    print(n)

    if n == 1:
        return n

    echo = 1 + mirror_printer(n - 1)
    print(echo)
    return echo


mirror_printer(3)
mirror_printer(10)


print("\nAufgabe 9 - Höhlenforscher")
# Höhlenforscher: Erstelle eine Funktion, die visualiert, wie eine Figur n-Level hinabsteigt und n-Level wieder hochsteigt. Beachte die Einrückungen.
# level_to_reach = 3
# current = 1
"""
Abstieg Level 1
    Abstieg Level 2
        Abstieg Level 3
        Aufstieg Level 3
    Aufstieg Level 2
Aufstieg Level 1
"""
cave = [
    ["_", "X", "X", "X", "X", "X"],
    ["X", "_", "X", "X", "X", "X"],
    ["X", "X", "_", "X", "X", "X"],
]


def cave_explorer(level_to_reach, current, cave):

    if current > level_to_reach:
        return

    player = "0"
    space = "_"
    current_level = []

    for i in cave:
        current_level.append(i[::])

    y = current - 1
    x = cave[y].index(space)
    cave[y][x] = player
    if "0" in cave[y - 1]:
        cave[y - 1][cave[y - 1].index(player)] = space

    for j in cave:
        print(j)
    print("")

    cave_explorer(level_to_reach, current + 1, cave)

    for j in current_level:
        print(j)
    print("")


cave_explorer(3, 1, cave)


# def cave_explorer(level_to_reach, current, cave):
#     if current > level_to_reach:
#         return

#     y = current - 1
#     x = cave[y].index("_")
#     cave[y][x] = "0"
#     current_level = []

#     for i in cave:
#         current_level.append(i[::])
#         print(i)

#     print("")
#     cave[y][x] = "_"

#     cave_explorer(level_to_reach, current + 1, cave)

#     for j in current_level:
#         print(j)

#     print("")


# cave_explorer(3, 1, cave)


print("\nAufgabe 10 - Ziffern zählen")


# Ziffern zählen: Schreibe eine Funktion, die die Ziffern einer Ganzzahl zählt.
def count_digits(n):
    if n < 10:
        return 1

    return 1 + count_digits(n / 10)


print(count_digits(203))
print(count_digits(53203))


print("\nAufgabe 11 - Summe verschachtelte Liste")


# Schreibe eine Funktion, die alle Zahlen in einer tiefer verschachtelten Liste summiert.
# [1, [2,3, [3,4], 2],12]
def nested_sum(lst):
    return sum(x if isinstance(x, int) else nested_sum(x) for x in lst)


print(nested_sum([1, [2, 3, [3, 4], 2], 12]))


print("\nAufgabe 12 - Binary Search")
# Implementiere binary search rekursiv.


def binary_search(arr, low, high, x):
    mid = (low + high) // 2
    if low > high:
        return None

    if x == arr[mid]:
        return mid
    elif x < arr[mid]:
        return binary_search(arr, low, mid - 1, x)
    else:
        return binary_search(arr, mid + 1, high, x)
    # return None if low > high else mid if arr[mid] == x else binary_search(arr, mid + 1, high, x) if x > arr[mid] else binary_search(arr, low, mid - 1, x)


print(binary_search([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], 0, 14, 11))

print("\nAufgabe 13 - Echo")
# Echo: Nehme einen String der Stück für Stück verkleinert wird (jeweils 1. Buchstaben entfernen) und am Ende wieder Stück für Stück zusammengesetzt wird, aber dieses Mal mit Großbuchstaben
"""
hello
ello
llo
lo
o
O
LO
LLO
ELLO
HELLO
"""


def echo(word):
    if word == "":
        return ""
    print(word)
    echo(word[1:])
    print(word.upper())


echo("hello")
