MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk": 0,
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
    "cost": 0.0
}
Machine_On = True

#Function to add coins

def coins_add (coff):
    coffee = coff
    print(f"Your order: {coffee}")
    print("please insert coins.")
    quarters = int(input("How many quarters? "))
    dimes = int(input("How many dimes? "))
    nickles = int(input("How many nickles? "))
    pennies = int(input("How many pennies? "))
    total_amount = float(quarters*0.25 + dimes*0.10 +nickles*0.05 + pennies*0.01)
    return round(total_amount, 2)


#Update resources

def resources_updates(coff,amount):
    water = resources["water"] - MENU[coff]["ingredients"]["water"]
    milk = resources["milk"] - MENU[coff]["ingredients"]["milk"]
    coffee = resources["coffee"] - MENU[coff]["ingredients"]["coffee"]
    if water >= 0:
        resources["water"] = water
    else:
        print("Sorry not enough water")
        return None
    if milk >= 0:
        resources["milk"] = milk
    else:
        print("Sorry not enough milk")
        return None
    if coffee >= 0:
        resources["coffee"] = coffee
    else:
        print("Sorry not enough coffee")
        return None

    coin_change = amount - MENU[coff]["cost"]
    if coin_change >= 0:
        resources["cost"] = resources["cost"] + MENU[coff]["cost"]
        return round(coin_change,2)
    else:
        print("Sorry not enough coins")
        return None


#Print Report for all Resources

while Machine_On:
    choice = input("Would you like a coffee? (Espresso/Latte/Cappuccino): ").lower()
    if choice == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${resources['cost']}")
    elif choice in ["espresso", "latte", "cappuccino"]:
        float_amount = coins_add(choice)
        change = resources_updates(choice,float_amount)
        if change is not None:
            print(f"Here is ${change} in change.")
            print(f"Here is your {choice} Enjoy!")
    elif choice == "off":
        Machine_On = False
    else:
        print("Please enter valid option")


















