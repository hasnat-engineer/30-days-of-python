""" Message
Make a list containing a series of message.write a function print each message
 """

messages = [
    "Keep learning.",
    "Never give up.",
    "Practice makes progress.",
    "Believe in yourself."
]

def show_messages(messages):
    """ Print each text message"""
    print("\nThe follwong messages are:")
    for message in messages:
        print(message)

show_messages(messages)


""" 
Sending messages: write a programe that take messages and sent it 
Archive messages: print both list to show that the orignal list has retained the messages
 """

def print_sent_messages(messages, sent_messages):
    """ Move each message to sent messages after printing """
    while messages:
        current_message = messages.pop()
        print(f"\nSending messages: {current_message}.")
        # move current message in to sent messages
        sent_messages.append(current_message)


def show_messages(sent_messages):
    """ print each message from sent messages """
    print('The following message have been sent:')
    for sent_message in sent_messages:
        print(sent_message)



messages = [
    "Keep learning.",
    "Never give up.",
    "Practice makes progress.",
    "Believe in yourself."
]

sent_messages = []

print_sent_messages(messages[:], sent_messages)
show_messages(sent_messages)

print(messages)
print(sent_messages)