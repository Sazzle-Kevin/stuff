# Pseudo Code
## Head

num_ex = 0


def abstand(n):
    print("\n" * n, end="")


def n_ex(t):
    global num_ex
    num_ex += 1
    abstand(1)
    print(f"   Aufgabe {num_ex} - {t}   ".center(100, "="))
    abstand(6)


#
## Aufgabe 1:
n_ex("Calculate the Average of a Set of Numbers")

# Create program that calculates the average score of a class
#   Take a list of student scores as input
#   Add up all scores
#   Divide total by number of scores
#   Output average score
##

# scores = []

# while True:
#     input_score = input(
#         'Please input score. To total all scores and finish program, pls enter "total".'
#     )
#     try:
#         scores.append(float(input_score))
#         print("\n", scores)
#     except:
#         if input_score == "total":
#             print(f"\nThe average score is: {round(sum(scores) / len(scores), 2)} !")
#             break
#         print("Please enter a valid score")


#
## Aufgabe 2:
n_ex("Determine If a Number Is Prime")

# Create program to determine if given number is prime.
# Program should:
#   Take single number as imput
#   Test prime
#   If so, output "Prime"; otherwise "Not Prime"
##

# while True:
#     test_num = input('Please type a number to see if it is prime. Press "q" to quit.')
#     try:
#         if int(test_num) == float(test_num) and int(test_num) > 1:
#             for n in range(2, int(test_num)):
#                 if int(test_num) % n == 0 and int(test_num) != n:
#                     print("\nNot Prime")
#                     break
#             else:
#                 print("\nPrime")
#         else:
#             print("\nInput was no whole number over 1. Try again.")
#     except:
#         if test_num == "q":
#             print("\nVorgang wird beendet. Einen schönen Tag noch!")
#             break
#         print("\nInput was no whole number over 1. Try again.")


#
## Aufgabe 3:
n_ex("Simulate a Simple Vending Machine")

# Create program to simulate a vending machine
# Program should:
#   Display list of items with their prices
#   Take user input for item selection and amount of money inserted
#   Check if amount is sufficient
#     if so: dispense item and calculate change
#     else: inform user more money is required
##

items = {
    "chocolate": 1.50,
    "soda": 1.50,
    "candy": 0.80,
    "salad": 2.50,
    "booster_pack": 9.00,
}

while True:
    print("\n")
    money_total = 0
    for i in items:
        print(i, "=", f"{items[i]:.2f}", "€")
    chosen_item = input("\nWelcome.\nPlease enter selected item: ")
    if chosen_item in items:
        while money_total < items[chosen_item]:
            insert_money = input(
                f'Please insert {(items[chosen_item] - money_total):.2f}€ to purchase {chosen_item}. Or input "q" to get your money back and exit purchase: '
            )
            try:
                money_total += float(insert_money)
                print(f"\nYou inserted: {float(insert_money):.2f}€.")
            except:
                if insert_money != "q":
                    print("\nYou did not input money.")
                    continue
                else:
                    print(
                        f"\nYour purchase was canceled. Your change: {money_total:.2f}€. Have a nice day!\n\n\n"
                    )
                    break
        if insert_money == "q":
            continue
        else:
            print(
                f"\nThanks for your purchase! Your change: {(money_total - items[chosen_item]):.2f}€. Purchased item: {chosen_item}. Have a great day!."
            )
    else:
        print(f"\n{chosen_item} was not found.")
