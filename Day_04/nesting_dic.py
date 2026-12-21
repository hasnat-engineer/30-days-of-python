# Nesting 

# A list of dictionary

alien_0 = {'color': 'green', 'points': 5}
alien_1 = {'color': 'yellow', 'points': 10}
alien_2 = {'color': 'read', 'points': 15}

aliens = [alien_0, alien_1, alien_2]

for alien in aliens:
    print(alien)

# lets create a empty list

aliens_0 = []

# Lets create 30 alien

for alien in range(30):
   new_alien = {'color': 'green', 'points': 5}
   aliens_0.append(new_alien)

print(aliens_0)


# lets update first 5 alien color

for alien in aliens_0[:5]:
    alien['color'] = 'yellow'
    alien['points'] = 10

for alien in aliens_0[:5]:
    print(alien)


for alien in aliens_0[:5]:
    if alien['color'] == 'yellow':
        alien['color'] = 'read'
        alien['points'] = 15


for alien in aliens_0[:5]:
    print(alien)


# A list in a dictionary 

# store information about a pizza being order.

pizza = {
    'crust': 'thick',
    'topping': ['mushrooms', 'extra cheese']
}

# summarise the order

print(f"Pizza curst {pizza['crust']}")

for topping in pizza['topping']:
    print(f'\t{topping}')


favorite_languages = {
    'jen': ['python', 'c'],
    'sara': ['c'],
    'eric': ['python', 'c#']
}

for name, language in favorite_languages.items():
    print(f"\n{name.title()} favorite language are:")
    # we have list of languages 
    for lang in language:
        print(f"\t{lang.title()}")

# A dictionary in a dictionary

users = {
    'eric': {
        'first': 'eric',
        'last': 'math'
    },

    'mcure': {
        'first': 'marie',
        'last': 'paris'
    },
}


for user_name, user_info in users.items():
    print(f"\nUser name {user_name}")
    print(f"{user_info['first']}")