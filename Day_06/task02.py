# T SHIRT

def make_shirt(size, message):
    """ Display T shirt information """
    print(f"\nYour shirt size is: {size}")
    print(f"The message you wnat to print: ({message.upper()})")


make_shirt(30, 'i love python!')

# let used keyword argument
make_shirt(size=22, message='i love c#!')

# lets make default arugment the size of the shirt is larg by default

def make_shirts(size='large', message='i love python!'):
    """ Let display the information about shirt """
    print(f"\nYour shirt size is: {size.title()}")
    print(f"The message you wnat to print: ({message.upper()})")

# we used defalut arguments
make_shirts()

# let pass value
make_shirts('small', 'my favorite language is c')

""" It's mean that we pass both defalut values as argument """
