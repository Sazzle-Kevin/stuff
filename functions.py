### FUNCTIONS
## Head

aufgabe_num = 0


def abstand(n):
    print("\n" * (n - 1))


def Aufgabe(t):
    global aufgabe_num
    aufgabe_num += 1
    abstand(6)
    text = f"   Aufgabe {aufgabe_num} - {t}    "
    print(text.center(60, "="))
    abstand(0)


#
##
###
####
###
##
#


#
## Aufgabe 1:
Aufgabe("Sum of List Elements")

# Create func sum_list(numbers) that takes list of numbers and return sum:


def sum_list(numbers):
    # return sum(numbers)
    summe = 0
    for n in numbers:
        summe += n
    return summe


# list_num = [1, 2, 3]
sum_num = sum_list([1, 2, 3])

print(sum_num)


#
## Aufgabe 2:
Aufgabe("Repeated Greeting")

# Write func repeat_greeting(name, times) that prints greeting to name a specified number of times:


def repeat_greeting(name, times):
    print(f"\nHello {name}!" * times)


repeat_greeting("Bob", 3)


#
## Aufgabe 3:
Aufgabe("Factorial Calculation")

# Define func factorial(n) that returns factorial of given number n:
# Use loop (for/while) to multiply numbers from 1 to n
# Return factorial result


def factorial(n):
    result = 1
    for val in range(1, n + 1):
        result *= val
    return result


factorial(5)
# print(factorial(5))


#
## Aufgabe 4:
Aufgabe("Fibonacci Sequence Generator")

# Create func fibonacci(n) that returns a list containing the first n numbers of Fibonacci sequence:
# Use loop and conditionals to calculate each Fibonacci number
# Start sequence with 0 and 1, then build sequence up to n terms


def fibonacci(n):
    fibo_list = [0, 1]
    if n < 2:
        for num in range(n, 2):
            fibo_list.pop()
    else:
        for val in range(n - 2):
            fibo_list.append(sum(fibo_list[-2:]))
    return fibo_list


first_fibo_nums = fibonacci(10)
print(first_fibo_nums)


#
## Aufgabe 5:
Aufgabe("Maximum of Two Numbers")

# Write func max_of_two(a, b) that returns larger of two numbers
# Use if...else condition to compare a and b
# Return the greater value


def max_of_two(a, b):
    if a > b:
        return a
    else:
        return b


max_of_two(7, 4)
# print(max_of_two(7, 4))


#
## Aufgabe 6:
Aufgabe("Print a Pattern with Nested Loops")


# Design func print_triangle(rows) that prints a right-angled triangle of asterisks (*) with given number of rows
# Use nested loops: outer loop for rows, inner loop for printing asterisks in each row
# Each subsequent row should have one more asterisk than the previous row
def print_triangle(rows):
    for x in range(1, rows + 1):
        # print("*" * x)
        for val in range(x):
            print("*", end="")
        print()


print_triangle(6)


abstand(3)
