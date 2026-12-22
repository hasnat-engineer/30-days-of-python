""" INTRODUCTION TO WHILE LOOP """

# current_number = 1

# while current_number <= 5:
#     print(current_number)
#     current_number += 1



# prompt = input("Tell me something and I will repeat it back to you: ")
# prompt += "Enter quit to end programe: "

# message = ""

# while message != 'quit':
#     message = input(prompt)
#     if message != 'quit':
#         print(message)

# using a Flag


active = True

# while active:
#     """ Let store the prompt in message to take input form user """
#     message = input(prompt)

#     # let's check condition
#     if message == 'quit':
#         active = False
#     else:
#         print(message)


# using break to exit a loop

# while active:
#     message = input(prompt)

#     if message == 'quit':
#         break
#     else:
#         print(message)


counter = 0

while counter < 10:
    counter += 1

    if counter % 2 == 0:
        continue

    print(counter)

odd = []
for n in range(11):
    if n % 2 == 0:
        continue

    odd.append(n)

print(odd)