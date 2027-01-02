# The car class

class Car:
    """ A simple attempt to represent a car """

    def __init__(self, make, model, year):
        """ Initialize a attributes for car """
        self.make = make
        self.model = model
        self.year = year
        # setting a defult value for an attribute
        self.odometer = 0

    def descriptive_car(self):
        """ Get for mated descriptive_car """
        formated_car = f"{self.year}, {self.model}, {self.make}"
        return formated_car.title()

    def read_odometer(self):
        """ Print a statment to showing the car's mileage. """
        print(f"This car has {self.odometer} miles on it.")

my_car = Car('audi', 'a5', '2024')

print(my_car.descriptive_car())
my_car.read_odometer()


