# checking user name for website 

current_users = ['eric', 'tom', 'bob', 'hazel']
new_users = ['sara', 'forming', 'tom', 'eric']

for new_user in new_users:
    if new_user in current_users:
        print(f"Hi, {new_user} You are already enroll")
    else:
        print(f"Welcome, {new_user} you unique id is created.")


# Ordinal numnuers using if-elif_else chain

ordinal_numbers = list(range(6))

for i in ordinal_numbers:
    if i == 1:
        print(f"{i}st")
    elif i == 2:
        print(f"{i}nd")
    elif i == 3:
        print(f"{i}rd")
    elif i == 4:
        print(f"{i}th")
    elif i == 5:
        print(f"{i}th")


# No users

no_users = []

if no_users:
    for user in no_users:
        print(f"Hello, {user}")
    print("We have the following users are enroll.")
else:
    print("We need a users.")