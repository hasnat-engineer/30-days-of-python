# Working with list

magicians = ['eric', 'bob', 'tom']
for magician in magicians:
    print(magician)


# For loop
for i in range(5):
    print(f"Looping....{i}")

# for loop used mostly to ittrate for a sequence of charecters

message = 'looping'
for mess in message:
    print(mess)

# if we want to show idex

for idx, item in enumerate(message):
    print(idx, item)


for magi in magicians:
    print(f"{magi.title()}, that's was agrate show!")
    print(f"I can't wait to see your next trick, {magi.title()}.\n")


# Using range() to make a list of numbers

numbers = list(range(1, 5))
print(numbers)

# Even_numbers
even_numbers = list(range(2, 10, 2))
print(even_numbers)

# saquares number
saquares = []

for value in range(1, 11):
    saquare = value ** 2
    saquares.append(saquare)

print(saquares)

for value in range(11):
    # skip extra variable
    saquares.append(value**3)

print(saquares)

# simple statistics with a list of Numbers

digts = [1, 2, 3, 4, 5]

print(min(digts))
print(max(digts))
print(sum(digts))


# List comprehensions

""" 
List comprehension allow us to genrate the same squares list in just one line.
 """

square_numbers = [value**2 for value in range(1, 11)]
print(square_numbers)

odds = list(range(3, 11, 2))
print(odds)

cube_compr = [value**3 for value in range(11)]
print(cube_compr)