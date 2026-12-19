""" 
You can do some interesting work when you combine lists and if statements.
 """

# Checking for special items

requested_toppigs = ['mushrooms', 'green pepers', 'extra cheese']

for requseted_topping in requested_toppigs:
    """ Let display meesage if our pizza out of green pepers """
    if requseted_topping.lower() == 'green pepers':
        print(f"Sorry we are out of green pepers right know")
    else:
        print(f"Adding, {requseted_topping}")

print("----Finished making your pizza-----")


# Checking that a list is not empty

requseted_toppings_0 = []

if requseted_toppings_0:
    for requsted_topping_0 in requseted_toppings_0:
        print(f"Adding, {requsted_topping_0}")
    print(f"Finished making your pizza.")
else:
    print(f"Are you sure you wnat a plain pizza.")


# Using multiple list

available_toppings = ['mushrooms', 'olives', 'green peppers', 'pepperoni', 'extra cheese']

requsted_topping_1 = ['mushrooms', 'fench fries', 'extra cheese']

for req_tooping in requsted_topping_1:
    if req_tooping in available_toppings:
        print(f"Adding, {req_tooping}")
    else:
        print(f"\nSorry we don't have {req_tooping}")

print("Finished making your pizza")


# check emails
emails = ['hasnat@21591']

if emails:
    for email in emails:
        print("Hello, I am Hasnat.")

    print("Auto email was send")
else:
    print("Watting for emails.")