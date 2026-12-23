""" User info """

# user_information = {}

# user_name = "What is your name: "
# user_email = "Place enter your email: "


# active = True

# while active:
#     """ lets store the info in to a dic """
#     if quit != 'no':
#         name = input(user_name)
#         email = input(user_email)
#         user_information['name'] = name
#         user_information['email'] = email
#     else:
#         break

#     quit = input("Do you wnat to continoue: (yes/no):: ")

    

        
# update version 
user_list = []


active = True

while active:
    """ Let's take input form users """

    name = input("what is your name: ")
    email = input("Place enter your email: ")

    user_info = {}
    user_info['name'] = name
    user_info['email'] = email

    response = input("Do you want to continue? (yes/no): ")

    if response != 'yes':
        active = False

    user_list.append(user_info)


for user in user_list:
    print(f"{user['name']}")
    print(f"Your email adress is: ")
    print(f"\t{user['email']}")
    print("-----------------")


print(f"Total users: {len(user_list)}")


