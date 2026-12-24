""" MOVING ITEMS FORM ONE LIST TO ANOTHER """

# start with user that need to be verified
# and empty list to hold comfirmed users

unconfirmed_users = ['alice', 'eric', 'bob']
confirmed_users = []

while unconfirmed_users:
    # let's movie items
    current_user = unconfirmed_users.pop()

    print(f"Verifying users: {current_user.title()}")

    # lets move it to current users
    confirmed_users.append(current_user)

# display all confirmed users
print(f"\nThe following users have been confirmed:")
for confirmed_user in confirmed_users:
    print(confirmed_user)


# Removing all instances of specfic values from a list

pets = ['cat', 'dog', 'goldfish', 'cat']
print(pets)
# let's remove cat form the list

while 'cat' in pets:
    """ lets remove cat using remove """
    pets.remove('cat')

print(pets)


# Filling a dictionary with user input

responses = {}

# set plag
polling_active = True

while polling_active:
    """ prompt for the person's name and response """
    name = input("\nWhat is your name: ")
    response = input("Which mountain world you like to climb someday: ")

    # store the roesponse in the dictionary
    responses[name] = response

    # Find if any one else going to take poll .
    repeat = input("\nWould you like to let another person response (yes/no):")

    if repeat == 'no':
        polling_active = False


# Polling is complete show the results

print("\n------Poll Results-------")

for name, response in responses.items():
    print(f"{name.title()} would you like to climb {response.title()}")
