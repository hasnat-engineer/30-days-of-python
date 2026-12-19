""" 
Programming often involves examining a set of conditions and deciding which action to take based 
on those conditions.
 """

# A simple Example

cars = ['audi', 'bmw', 'subaru', 'toyota']

for car in cars:
    # lets add condition for bmw
    if car.lower() == 'bmw': # case is very important
        print(f"Oh, {car.title()} my favorit car.")
    else:
        print(car.title())


# check equality 
print(cars == 'audi')

# check inequality
print(cars != 'bmw')

requsted_topping = 'mushrooms'

if requsted_topping != 'anchovies':
    print('Hold the anchovies!')


# Numarical 

age_0 = 22
age_1 = 18

print(age_0 == 12)

# check multiple conditions
print(age_0 >= 1 or age_1 >= 22)
print(age_0 >= 1 and age_1 >= 21)

# Checking whether a value is in a lsit
requsted_toppings = ['mushrooms', 'onions', 'pineapple']
print('pineapple' in requsted_toppings)