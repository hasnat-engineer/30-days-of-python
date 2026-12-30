""" MOVIE TICKETS """

prompt = "For movie tickets you need to enter your age."
prompt += ""


active = True

while active:
    age = int(input(prompt))

    if age <= 3:
        print("The ticket is free")
        print("Enjoy your free ticket.")
    elif age > 3 and age < 12:
        print("Ticket fee 10$")
    elif age > 12:
        print("tiket fee is $15")