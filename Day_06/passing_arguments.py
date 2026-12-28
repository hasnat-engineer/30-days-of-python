""" POSITIONAL ARUMENTS
values are assigned to parameters based on their order in the function call.
 """

def describe_pet(animal_type, animal_name):
    """ Display information about pets """
    print(f'I have a {animal_type.title()}.')
    print(f"My {animal_type}'s name {animal_name.title()}.\n")


describe_pet('hamester', 'harry')

# Multiple arguments

describe_pet('dog', 'willie')
describe_pet('line', 'strong')


""" ORDER MATTERS IN POSITIONAL ARGUMENTS
Yes, You can get unexpected resluts if you mix up the order of the argument in a fuction
 """

# For example
describe_pet('willie', 'dog')
""" 
I have a Willie. (pet_type)
My willie's name Dog.(pet_name)
check this results the value is mix insted of animal type the output is animal_name
so the solution is using (Keyword arguments).
A keyword arguenmts is a name value pairs that pass to a function
 """

# KEYWORD ARGUMENTS

describe_pet(animal_type='hamester', animal_name='harry')

# Default Values

def describe_pets(animal_name, pet_type='dog'):
    """ Display infromation about pets """
    print(f"\nI have {pet_type.title()}.")
    print(f"My {pet_type}'s name is {animal_name.title()}.")

describe_pets('harry')

describe_pets(pet_type='cat', animal_name='zoo')

""" NOTE:
Python will ignore the parameter's default value because an explicit argument for pet_type.
 """
