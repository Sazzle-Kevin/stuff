#### Vending machine ####
items = {
    ("chocolate", 1): 1.50,
    ("soda", 2): 1.50,
    ("candy", 3): 0.80,
    ("salad", 4): 2.50,
    ("booster_pack", 5): 9.00,
}

while True:
    print("\n")
    insert_money = None
    money_total = 0
    for el in items:
        print(el[0], "=", items[el], "€")
    chosen_item = input("\nWelcome.\nPlease enter selected item: ")
    for ell in items:
        if chosen_item == ell[0] or chosen_item == str(ell[1]):
            while money_total < items[ell]:
                insert_money = input(
                    f'\nPlease insert {(items[ell] - money_total):.2f}€ to purchase {chosen_item}. Or input "q" to get your money back and exit purchase: '
                )
                try:
                    money_total += float(insert_money)
                except:
                    if insert_money != "q":
                        print("\n You did not input money.")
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
                    f"\nThanks for your purchase! Your change: {(money_total - items[ell]):.2f}€. Purchased item: {ell[0]}. Have a great day!."
                )
            break
    else:
        print(f"\n{chosen_item} was not found.")
