"""CARS
Write a function that store information about cars and store it into dictionary
 """

def make_car(manufacturer, model_name, **build_car):
    """ Build a dictionary containing everythin about car """
    build_car['manufacturer'] = manufacturer
    build_car['model_name'] = model_name

    return build_car


car = make_car('subaru', 'outback', color='blue', tow_package=True)
print(car)



# favorite books

def favorite_books(*books):
    """ Summrize books """
    print(f"\nMy favorites are:")
    for book in books:
        print(book)

books = ['crush course', 'Ai engineering', 'learn ML']
favorite_books(*books)
