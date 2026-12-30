# Favorite books

""" 
create a funtion that store book name , authour name, and books chapter optional
then disply a message
 """

def favorite_book(book_name, author, chapter=None):
    """ Display formated message about favorite book """
    if chapter:
        formated_book = {'bookname': book_name, 'author': author, 'chapters': chapter}
    else:
        formated_book = {'bookname': book_name, 'author': author,}

    return formated_book

book_store = favorite_book('pyhton', 'eric', 16)
print(book_store)

book_store = favorite_book('life', 'jack')
print(book_store)


