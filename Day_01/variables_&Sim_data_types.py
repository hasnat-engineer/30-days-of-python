# In this chapter you'll learn about the different kinds of data and It's types

""" Let's try using variable 
    variable name = message
 """

message = "Hello python world!"
print(message)



""" String:
A string is a series of charecters. Anything inside a quotes
 """

name = "Eric" # "Eric"--> Eric is a string
print(name)

# Changing case in a string with Methods

print(name.title())
print(name.upper())
print(name.capitalize())


# using f string to print message

print(f"Hello, {name.title()}.")

# adding whitespace using tabs or newlines

favorite_languages = "My favorite languages are:\nPython\nJava"
print(favorite_languages)

# we also reomove white spaces using strip l_strip for left and r_strip for right and strip for both sides
white_Spaces = "  Python    "
print(white_Spaces.strip()) # both sides
print(white_Spaces.lstrip()) # left side
print(white_Spaces.rstrip()) # right side

# Numbers

# Intergers
# you can (* - + /) ect

add = 2 + 2
sub = 2 - 3
div = 6 / 2
mul = 2 * 3

print(add)
print(sub)
print(div)
print(mul)


# Float
# any numbers with decimal points

num = 8.0000

# Multiple assigment

x, y, z = 0, 0, 0