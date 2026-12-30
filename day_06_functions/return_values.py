""" RETURN VALUES """

def get_formated_name(first_name, last_name):
    """ Display formated name """
    full_name = f'{first_name} {last_name}'

    return full_name.title()


formated_name = get_formated_name('jimi', 'hendrix')
print(formated_name)


# Making an argument optional 
# let's make middle name optional

def get_formated_name(first_name, last_name, middle_name=''):
    """ Retrun a full name """
    # used condition for middle name
    if middle_name:
        full_name = f'{first_name} {middle_name} {last_name}'
    else:
        full_name = f'{first_name} {last_name}'

    return full_name.title()


musician = get_formated_name('eric', 'bob', 'math')
print(musician)

""" 
Eric Math Bob (math)--> is middle name so the output 
 """

musician_0 = get_formated_name(first_name='eric', middle_name='math', last_name='bob')
print(musician_0)

# let's just print first and last name
musician_1 = get_formated_name('jimi', 'hendrix')
print(musician_1)


# Returning dictionary

def build_person(firs_name, last_name, age=None):
    """ Return a dictionary of information about person """
    person = {'first': firs_name, 'last': last_name}
    if age:
        person['age'] = age

    return person

person_info = build_person('eric', 'math', age=27)
print(person_info)


# using a while loop

def employee(first, last):
    """ Return employee information """
    full_name = f'{first} {last}'

    return full_name.title()

# let's create while loop to take input form users

while True:
    print("\nPlace tell me your name:")
    print("Enter 'q' at any time to quit.")

    f_name = input('First name: ')
    if f_name == 'q':
        break

    l_name = input('Last name: ')
    if l_name == 'q':
        break

    formated_name0 = employee(f_name, l_name)
    
print(formated_name0)