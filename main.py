from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine


menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()


is_on = True

while is_on:

    options = menu.get_items()
    choice = input(f"What would you like? {options}: ")

    if choice == "off":
        is_on = False
    elif choice == "report":
        coffee_maker.report()
        money_machine.report()
    else:
        drink = menu.find_drink(choice)
        if coffee_maker.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
               coffee_maker.make_coffee(drink)




# ---------------MY SOLUTION---------------

# turn_off = False
#
# while not turn_off:
#
#     user_choice = input(f"What would you like? {menu.get_items()}: ")
#
#     if user_choice == "off":
#         turn_off = True
#         continue
#
#     if user_choice == "report":
#         coffee_maker.report()
#         money_machine.report()
#
#     drink = menu.find_drink(user_choice)
#
#     if drink:
#         print(f"You have selected {user_choice} which costs ${drink.cost}.")
#
#         if coffee_maker.is_resource_sufficient(drink):
#             if money_machine.make_payment(drink.cost):
#                 coffee_maker.make_coffee(drink)