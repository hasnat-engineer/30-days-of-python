""" CREATING AND USISNG A CLASS """

# CREATING THE DOG CLASS
class Dog:
    """ A simple attempt to model a class """

    def __init__(self, name, age):
        """ Initialize name and age atttributes """
        self.name = name # atribute
        self.age = age

    def sit(self): # method
        """ Sumulate a dog sitting in response to a command. """
        print(f"{self.name} is now sitting.")

    def roll_over(self): # method
        """ Sumulate a rolling over in response to a command """
        print(f"{self.name} rolled over!")


# making instance from class
my_dog = Dog('willie', 6)
print(f"My dog's name is {my_dog.name}")
print(f"My dog's is {my_dog.age} age year old.\n")

# calling methods
my_dog.sit()
my_dog.roll_over()

# creating multiple instance
# You can create many instance form class
your_dog = Dog('lucy', 3)

print(f"My dog's name is {your_dog.name}")
print(f"My dog's is {your_dog.age} age year old.\n")

# calling methods
your_dog.sit()
your_dog.roll_over()