""" Restaurant:
 """

class Restaurant:
    """ A simple attempt to represent a restaurant """

    def __init__(self, 	restaurant_name, cuisine_type):
        """ Initialize attributes to describe a resturent """
        self.	restaurant_name = 	restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        """ Describe aresturant name and cuisine type """
        print(f"\nRestaurant name is: {self.restaurant_name}")
        print(f"Cuisine type is: {self.cuisine_type}")

    def open_restaurant(self):
        """ Display restaurant is open """
        print(f"Restaurant is open.\n")


# creating instance form class
my_restaurant = Restaurant('KFC', 'meet')

# calling attributes
print(my_restaurant.describe_restaurant)
print(my_restaurant.cuisine_type)

# calling methode
my_restaurant.describe_restaurant()
my_restaurant.open_restaurant()

# Three different instance from calss

kfc = Restaurant("KFC", "Musrooms")
kfc.describe_restaurant()
kfc.open_restaurant()

pes = Restaurant('peshawer', 'pizza')
pes.describe_restaurant()
pes.open_restaurant()