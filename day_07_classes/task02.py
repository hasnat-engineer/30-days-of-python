# User

class User:
    """ A simple attempt to user profile """

    def __init__(self, first_name, last_name):
        """ Initialize user profile attributes """
        self.first_name = first_name
        self.last_name = last_name

    def describe_user(self):
        """ Describe user profile """
        print(f"Hello, {self.first_name.title()} {self.last_name.title()}!")

    def greet_user(self):
        """ Dispaly greeting """
        print("I know you love python.")


user_profile = User('eric', 'math')

user_profile.describe_user()
user_profile.greet_user()
