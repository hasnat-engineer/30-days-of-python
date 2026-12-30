""" PASSING AN ARBITRARY NUMBER OF ARGUMENTS """

""" For example user want to order pizza.we don't know how many topping user need
so we create a number of attributes.
 """

def make_pizza(*toppings):
    """ print a list of topping that have beeb requested """
    print(toppings)


make_pizza('pepperoni')
make_pizza('mushrooms', 'green peppers', 'extra cheese')

""" NOTE:
it's except single value also and mutiple values also
*topping tell python to make tuple of toppings
 """

# know we can replace print() call with a for loop to print toppings

def make_pizza(*toppings):
    """ Summarize the pizza we are about to make. """
    print(f"\nMaking pizza with the following toppings:")
    for topping in toppings:
        print(f"- {topping}")


make_pizza('mushrooms', 'green peppers', 'extra cheese')


# Mixing positional and arbitrary arguments
def make_pizza(size, *toppings):
    """ Summarize the pizza user want """
    print(f"\nMaking a {size}-inch pizza with the following toppings:")

    for topping in toppings:
        print(f"- {topping}")


make_pizza(16, 'mushrooms', 'green peppers')

""" NOTE:
You'll often see the genric parameters name *args, which collects arbitrary positional arguments like this
 """

# using arbitrary keyword arguments

def build_profile(first, last, **user_info):
    """ Build a dictionary containing everything we know about a user. """
    user_info['first_name'] = first
    user_info['last_name'] = last

    return user_info


user_prifile = build_profile('albert', 'einstein', location = 'princeton', field = 'physics')
print(user_prifile)


""" NOTE:
You'll often see the parammeter name **kwarg used to called nonspecific keyword argumets
 """