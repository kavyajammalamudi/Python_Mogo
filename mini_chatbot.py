# Simple Chatbot Project

def chatbot():
    responses = {
        "hi": "Hello! How can I help you?",
        "hello": "Hi there! ",
        "how are you": "I'm just a bot, but I'm doing great!",
        "bye": "Goodbye! Have a nice day ",
        "time": "Sorry, I can’t tell the time yet"
    }

    print("Chatbot:welcome to chatbot")

    while True:
        user = input("You: ").lower()

        if user in responses:
            print("Chatbot:", responses[user])
            if user == "bye":
                break
        else:
            print("Thank you")

# Run chatbot
chatbot()
