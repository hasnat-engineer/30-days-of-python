# let's create a book dictionary that user enter books

list_books = []

def book_collections(book_name, author):
    """ Return collection of books """
    books = {'book': book_name, 'author': author}

    return books


# while loop

while True:

    # book name input
    book_name = input("\nEnter book name: ")

    # author name input
    author_name = input("Enter author name: ")

    # let's provide information in to the function
    book_dict =book_collections(book_name, author_name)

    list_books.append(book_dict)
    print("\nBook added successfully!")
    repeat = input("\nDo you wnat to quit (y/n): ")
    if repeat == 'y':
        break

def book_store(list_books):
    """ Display all collection of books """
    for values in list_books:
        print(f"\nBook name: {values['book'].title()}")
        print(f"author name: {values['author'].title()}")

    # totla collection
    print(len(list_books))

book_store(list_books)







