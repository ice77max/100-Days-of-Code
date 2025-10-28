MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}


def ask_what_coffe():
    """Ask what coffe user want? Show prices"""
    print("Coffee's available")
    print('Espresso:    $1.50')
    print('Latte:       $2.50')
    print('Cappuccino:  $3.00')


def insert_coins():
    quarters = int(input("How many quarters?: ")) / 4
    dimes = int(input("How many dimes?: ")) / 10
    nickles = int(input("How many nickles?: ")) / 20
    pennies = int(input("How many pennies?: ")) / 100
    money_put_in = quarters + dimes + nickles + pennies
    return money_put_in


def order_coffee(what_coffee):
    new_resources = {"water": resources["water"] - MENU[what_coffee]["ingredients"]["water"]}
    if what_coffee != "espresso":
        new_resources["milk"] = resources["milk"] - MENU[what_coffee]["ingredients"]["milk"]
    elif what_coffee == "espresso":
        new_resources["milk"] = resources["milk"]
    new_resources["coffee"] = resources["coffee"] - MENU[what_coffee]["ingredients"]["coffee"]
    return new_resources


def if_enough_resources_for_espresso(what_coffee):
    """Check if the resources are sufficient returns True or False"""
    if resources["water"] >= MENU[what_coffee]["ingredients"]["water"] and \
        resources["coffee"] >= MENU[what_coffee]["ingredients"]["coffee"]:
        return True
    else:
        return False


def if_enough_resources_other_coffee(what_coffee):
    """Check if the resources are sufficient returns True or False"""
    if resources["water"] >= MENU[what_coffee]["ingredients"]["water"] and \
            resources["coffee"] >= MENU[what_coffee]["ingredients"]["coffee"] and \
            resources["milk"] >= MENU[what_coffee]["ingredients"]["milk"]:
        return True
    else:
        return False


def if_enough_resources(what_coffee):
    """Check if the resources are sufficient returns True or False"""
    if what_coffee == "espresso":
        return if_enough_resources_for_espresso(what_coffee)
    else:
        return if_enough_resources_other_coffee(what_coffee)


money = 0

# ~START~
run = True
while run:
    ask_what_coffe()

    typed_in_correctly = False

    # User input. What coffe they want.
    while not typed_in_correctly:
        ordered_coffee = input('What coffee would you like to order? ').lower()
        # Turn down coffee machine by entering "off"
        if ordered_coffee == "off":
            quit()
        # Print report
        elif ordered_coffee == 'report':
            print(resources)
            print(money)

        elif ordered_coffee == "espresso" or ordered_coffee == "cappuccino" or ordered_coffee == "latte":
            typed_in_correctly = True
        else:
            print("Opps, Seems like you typed in a wrong order")

    # Check if enough resources
    enough_resources = False
    if not enough_resources:
        enough_resources = if_enough_resources(ordered_coffee)
        if not enough_resources:
            print('Sorry but it seems that we dont have enough resources to prepare your coffee')
            quit()

    print("Pleas insert coins:")
    # Proces coins
    money_put_in = insert_coins()
    # Check if transaction is successful. Serve the coffee and deduct resources
    if money_put_in < MENU[ordered_coffee]['cost']:
        print(f"Not enough money to purchase the coffee. {money_put_in} was refunded")
    elif money_put_in >= MENU[ordered_coffee]['cost']:
        # Give change back
        change = money_put_in - MENU[ordered_coffee]['cost']
        money = MENU[ordered_coffee]['cost']
        # reducing resources
        resources = order_coffee(ordered_coffee)
        print(f"\nHere is your {ordered_coffee}")
        print(f"Your change is: {change}\n")