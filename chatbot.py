'''print("Hello! I am PyBot.")
print("I am your friendly chatbot.")'''



'''print("Hello! I am PyBot.")

name = input("What is your name? ")

print("Nice to meet you,", name)
print("Welcome to my chatbot!")'''



'''print("Hello! I am PyBot.")

user_message = input("You: ")

if user_message == "hello":
    print("PyBot: Hi there! How can I help you?")
else:
    print("PyBot: I don't understand that yet.")'''



'''print("Hello! I am PyBot.")

user_message = input("You: ")

if user_message == "hello":
    print("PyBot: Hi there!")
elif user_message == "hi":
    print("PyBot: Hey! How are you?")
elif user_message == "good morning":
    print("PyBot: Good morning! Have a nice day.")
else:
    print("PyBot: I don't understand that yet.")'''



'''print("Hello! I am PyBot.")

user_message = input("You: ").lower()

if user_message == "hello":
    print("PyBot: Hi there!")
elif user_message == "hi":
    print("PyBot: Hey! How are you?")
elif user_message == "how are you":
    print("PyBot: I'm doing great! How about you?")
elif user_message == "bye":
    print("PyBot: Goodbye! Have a nice day!")
else:
    print("PyBot: Sorry, I don't understand that.")'''


'''def greet():
    print("Hello! Welcome to PyBot.")

greet()
print("Hello! I am PyBot.")

while True:

    user_message = input("You: ").lower()

    if user_message == "hello":
        print("PyBot: Hi there!")

    elif user_message == "hi":
        print("PyBot: Hey! How are you?")

    elif user_message == "how are you":
        print("PyBot: I'm doing great!")

    elif user_message == "bye":
        print("PyBot: Goodbye! Have a nice day!")
        break

    else:
        print("PyBot: Sorry, I don't understand that.")'''



'''ef chatbot():
    print("Hello! I am PyBot.")

chatbot()'''


'''def chatbot():
    print("Hello! I am PyBot.")

    while True:
        user_message = input("You: ").lower().strip()

        if user_message == "hello":
            print("PyBot: Hi there!")

        elif user_message == "hi":
            print("PyBot: Hey! How are you?")

        elif user_message == "how are you":
            print("PyBot: I'm doing great!")

        elif user_message == "what is your name":
            print("PyBot: My name is PyBot!")

        elif user_message == "what can you do":
            print("PyBot: I can answer basic greetings and simple questions!")

        elif user_message == "bye":
            print("PyBot: Goodbye! Have a nice day!")
            break

        else:
            print("PyBot: Sorry, I don't understand that.")


chatbot()'''


'''def get_response(user_message):

    if user_message == "hello":
        return "Hi there!"

    elif user_message == "hi":
        return "Hey! How are you?"

    elif user_message == "how are you":
        return "I'm doing great!"

    elif user_message == "what is your name":
        return "My name is PyBot!"

    elif user_message == "what can you do":
        return "I can answer basic greetings and simple questions!"

    elif user_message == "bye":
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I don't understand that."


def chatbot():

    print("Hello! I am PyBot.")

    while True:

        user_message = input("You: ").lower().strip()

        response = get_response(user_message)

        print("PyBot:", response)

        if user_message == "bye":
            break


chatbot()'''


# Importing random module 
'''import random

# Function to generate chatbot responses
def get_response(user_message):
    """ Return an appropriate response based on user input."""

    if user_message == "hello":
        responses = ["Hi there!", "Hey!", "Hello! How are you?"]
        return random.choice(responses)

    elif user_message == "hi":
        return "Hey! How are you?"

    elif user_message == "how are you":
        return "I'm doing great!"

    elif user_message == "what is your name":
        return "My name is PyBot!"

    elif user_message == "what can you do":
        return "I can answer basic greetings and simple questions!"

    elif user_message == "bye":
        return "Goodbye! Have a nice day!"

    elif user_message == "thank you":
        return "You're welcome!"

    elif user_message == "who created you":
        return "I was created as a Python project."

    elif user_message == "tell me a joke":
        return "Why do programmers prefer dark mode? Because light attracts bugs!"

    else:
        return "Sorry, I don't understand that."


def chatbot():

    print("Hello! I am PyBot.")

    while True:

        user_message = input("You: ").lower().strip().rstrip("!?.,")

        response = get_response(user_message)

        print("PyBot:", response)

        if user_message == "bye":
            break


chatbot()'''



# Importing random module
import random


# Function to generate chatbot responses
def get_response(user_message):
    """Return a response based on user input."""

    if user_message == "hello":
        responses = ["Hi there!", "Hey!", "Hello! How are you?"]
        return random.choice(responses)

    elif user_message == "hi":
        return "Hey! How are you?"

    elif user_message == "how are you":
        return "I'm doing great!"

    elif user_message == "what is your name":
        return "My name is PyBot!"

    elif user_message == "what can you do":
        return "I can answer basic greetings and simple questions!"

    elif user_message == "thank you":
        return "You're welcome!"

    elif user_message == "who created you":
        return "I was created as a Python project."

    elif user_message == "tell me a joke":
        return "Why do programmers prefer dark mode? Because light attracts bugs!"

    elif user_message == "bye":
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I don't understand that."


# Main chatbot function
def chatbot():
    print("Hello! I am PyBot.")

    while True:
        user_message = input("You: ").lower().strip().rstrip("!?.,")
        response = get_response(user_message)

        print("PyBot:", response)

        if user_message == "bye":
            break


# Start the chatbot
if __name__ == "__main__":
    chatbot()


