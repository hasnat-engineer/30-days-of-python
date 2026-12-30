
def make_pizza(size, *toppings):
    """ Summrize the pizza user want to make """
    print(f"\nMaking a {size}- of pizza with the following toppings:")
    for topping in toppings:
        print(f"- {topping}")