# mini_chatbot.py

def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "your name" in user_input:
        return "I'm a mini chatbot created by you!"
    elif "bye" in user_input:
        return "Goodbye! Have a nice day 😊"
    elif "how are you" in user_input:
        return "I'm doing great, thanks for asking! How about you?"
    else:
        return "Sorry, I don't understand that yet. I'm still learning!"

# main loop
print("🤖 Mini Chatbot (type 'bye' to exit)\n")

while True:
    user = input("You: ")
    if user.lower() == "bye":
        print("Bot:", chatbot_response(user))
        break
    else:
        print("Bot:", chatbot_response(user))
