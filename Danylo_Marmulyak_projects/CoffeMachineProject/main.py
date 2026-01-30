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
machine_working = True

def make_report(resources_dict):
    temp = ""
    for item, amount in resources_dict.items():
        temp += f"{item}: {amount}\n"
    return temp
profit = 0

def is_resources_sufficient(order_ingredients):
    for item in order_ingredients:
        if order_ingredients[item] >= resources[item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True

def is_transaction_suc(money_received, drink_cost):
    if money_received >= drink_cost:
        change = round(money_received - drink_cost, 2)
        print(f"Here is your change ${change}")
        global profit
        profit += drink_cost
        return True
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False


def make_coffe(drink_name, order_ingredients):
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    print(f"Here is your {drink_name}")

def coin_process():
    print("Please insert coins.")
    total = int(input("How many quarters do you insert?: ")) * 0.25
    total += int(input("How many dimes do you insert?: ")) * 0.1
    total += int(input("How many nickles do you insert?: ")) * 0.05
    total += int(input("How many pennies do you insert?: ")) * 0.01
    return total

while machine_working:
    clients_choice = input("What do you like? (espresso/latte/cappuccino):\n")
    if clients_choice == "off":
        machine_working = False
        print("Thank you! Have a nice day!")
    elif clients_choice == "report":
        print(make_report(resources))
        print(f"money: ${profit}")
    else:
        drink = MENU[clients_choice]
        if is_resources_sufficient(drink['ingredients']):
            payment = coin_process()
            if is_transaction_suc(payment, drink["cost"]):
                make_coffe(clients_choice, drink["ingredients"])
















