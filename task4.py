print("Welcome to My Chatbot")

while True:

    msg = input("You : ")

    msg = msg.lower()

    if msg == "hello":
        print("Bot : Hi!")

    elif msg == "how are you":
        print("Bot : I am fine, thanks.")

    elif msg == "what is your name":
        print("Bot : My name is SimpleBot.")

    elif msg == "bye":
        print("Bot : Goodbye")
        break

    else:
        print("Bot : Sorry, I don't understand.")