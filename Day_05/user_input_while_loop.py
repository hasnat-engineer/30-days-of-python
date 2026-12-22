""" USER INPUT AND WHILE LOOP """

# how to get input from user

# message = input("Tell me something and I will repeat it back to you: ")
# print(message)

# write a clear prompt

# name = input("Place enter your name: ")
# print(f"Hello, {name.title()}!")


""" Sometimes you'll want to write the prompt that longer then one line """

prompt = "If you share your name, we can personalize that message you see."
prompt += "\nWhat is your name: "

# name = input(prompt)
# print(f"Hello, {name.title()}")


# Using input to accept numerical input

age = input("How old are you? ")
print(age)

# let's check type of age

print(type(age)) #<class 'str'> so input is string

# if we comperision so we do type casting

print(int(age) >= 12) # True

""" NOTE:
if we check it without type casting it's type error

type error 'not supported between instance of 'str' and 'int'
 """

