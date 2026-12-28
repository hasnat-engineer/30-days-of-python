""" FUNCTION
A function in Python is a reusable block of code that performs a specific task and only runs when called
""" 


# Here's is a simple function

def greet_user():
    """ Display simple greeting """
    print("Hello!")


greet_user()

# passing information in a function

def greet_user(username):
    """ Display simple greeting """
    print(f"Hello, {username.title()}!")


greet_user('eric')

""" NOTE:
Argument and Parameters
def --> keyword
greet_user --> function name
greet_user(variable) username is example of parameter
greet_user('eric') --> a piece of information pass through function is know as aurgument
 """