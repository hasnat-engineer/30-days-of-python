# Working with a part of list
# Slicing a list

players = ['charles', 'tome', 'bob', 'eric']

print(players[0: 3]) # 0-charles, 1-tome, 2-bob

print(players[2:]) #start form 2index end with last index item

print(players[:3]) # start from 0 index end with 3 index

print(players[:-3]) # it's first index. reverse order index start from -1 not zero


# Loopint through slice

for player in players[:2]:
    print(f"Hi, {player.title()} Welcome!")


# Copying a list

copy_list = players[:]
print(copy_list)