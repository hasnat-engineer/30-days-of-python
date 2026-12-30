"""List:
List is the collection of itmes in a particular oder.
You can make list of the alphabet, digits or max both number in alaphabet
 """

names = ['eric', 'tom', 'haddy']
print(names)

numarical_list = [1, 2, 3, 4, 5]
print(numarical_list)

# both numarical and alphabet
max_list = ['a', 'b', 1, 3, 4]
print(max_list)


# Index position start form 0, NOt 1
names = names = ['eric', 'tom', 'haddy']

# lets print 'eric'
print(names[0]) # index 0

# let's print message
print(f"Hello, {names[1]}.")

# Modifying, Adding and Removing Elements

# 01 mdoifying list using index
names[0] = 'bob'
print(names) # replace eric with bob


# 02 Adding elements to a list using method (append, extend, insert)

names.append('eric')
print(names) # append at the end not start

names.insert(0, 'hazel')
print(names) # we add the items using index

names.extend(['noman', 'sara']) # if we want to add list of items
print(names)


# Removing items form the list (del statement) pop() method

del names[0]
print(names) # index 0 'hazel' will removed

# pop()
remove_item = names.pop()
print(f"Hi, {remove_item.title()} you are not alowed for admition.")


# we also pop items from any position
favor_language = names.pop(3)
print(f"{favor_language.title()}, your favorite language is python.")

# Remove items form value using reomove
names.remove('tom')
print(names)

# organizing list using sort and sorted

alph = ['a', 'd', 'c', 'b' ]

# sorting list temporally with sorted() Function
print(sorted(alph))

alph = ['a', 'd', 'c', 'b' ]
# sorting list permanently with sort() Function
alph.sort()
print(alph)

# printing list in reverse order 
alph.reverse()
print(alph)