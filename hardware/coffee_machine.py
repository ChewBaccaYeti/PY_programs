def coffee_machine():
    current_resource = {
        "water": 500,
        "milk": 250,
        "coffee": 175,
        "money": 20,
    }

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
            "cost": 2.5,
        },
    }

    def is_resource_sufficient(order_ingredients):
        """_summary_ -> Returns True when order can proceed, False if resources are insufficient

        Args:
            order_ingredients (_type_): _dict_

        Returns:
            _type_: _bool_
        """ ""
        for item in order_ingredients:
            if order_ingredients[item] >= current_resource[item]:
                print(f"Sorry, there is not enough {item}.")
                return False
        return True

    def process_coins():
        """_summary_ -> Return the total calculated from coins inserted.

        Returns:
            _type_: _float_
        """ ""
        print("Please, insert coins.")
        total = int(input("How many quarters? -> ")) * 0.25
        total += int(input("How many dimes? -> ")) * 0.1
        total += int(input("How many nickles? -> ")) * 0.05
        total += int(input("How many pennies? -> ")) * 0.01
        return total

    def is_transaction_successful(money_received, drink_cost):
        if money_received >= drink_cost:
            change = round(money_received - drink_cost, 2)
            print(f"Here is ${change} in change.")
            nonlocal profit
            profit += drink_cost
            return True
        else:
            print("Not enough money.")
            return False
    
    def make_coffe(drink_name, order_ingredients):
        for item in order_ingredients:
            current_resource[item] -= order_ingredients[item]
        print(f"Here is your {drink_name}!")

    # repeat_choice = True
    machine_is_one = True

    profit = 0

    while machine_is_one:
        choice = (
            input("What would you like?\n(espresso/latte/cappuccino)\n->")
            .lower()
            .strip()
        )

        if choice == "off":
            machine_is_one = False
        elif choice == "report":
            print(current_resource)
            print(f"Water: {current_resource['water']}ml")
            print(f"Milk: {current_resource['milk']}ml")
            print(f"Coffee: {current_resource['coffee']}ml")
            print(f"Money: ${current_resource['money']}")
        else:
            drink = MENU[choice]
            print(drink)
            if is_resource_sufficient(drink["ingredients"]):
                payment = process_coins()
                if is_transaction_successful(payment, drink["cost"]):
                    make_coffe(choice, drink["ingredients"])


coffee_machine()
