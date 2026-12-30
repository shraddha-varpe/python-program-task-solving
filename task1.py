def chatbot():
    print("Welcome to Python Chatbot!")
    print("Type 'bye' to exit the chatbot.")

    while True:
        user = input("You: ").lower()

        if user == "hello" or user == "hi":
            print("Bot: Hi! How can I help you?")

        elif user == "how are you":
            print("Bot: I am fine, thank you!")

        elif user == "what is your name":
            print("Bot: I am a Python Chatbot.")

        elif user == "thank you" or user == "thanks":
            print("Bot: Welcome!")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day!")
            break

        else:
            print("Bot: Sorry, I don't understand.")

chatbot()