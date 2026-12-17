""" Tuple
Tuple is just like a list, except you use parentheses insted of square brackers.
same index as list but it's imutibale not 
 """

dimensions = (200, 2)
print(dimensions[0])
print(dimensions[1])

# if we want to add the new value

""" dimensions[0] = 456
print(dimensions) 

 dimensions[0] = 456
    ~~~~~~~~~~^^^
TypeError: 'tuple' object does not support item assignment
"""

# we also used for loop. looping throug each value

for value in dimensions:
    print(value)


