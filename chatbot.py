print("🤖 Chatbot: Hi, I'm your AI friend! Type 'bye' to exit.")
while True:
    user = input("You: ").lower()
    if 'hi' in user or 'hello' in user:
        print("Chatbot: Hello! How can I help you today?")
    elif 'name' in user:
        print("Chatbot: I'm a simple AI bot made by Nancy 😄")
    elif 'weather' in user:
        print("Chatbot: It's always sunny in the AI world ☀️")
    elif 'bye' in user:
        print("Chatbot: Bye! Have a great day 🌸")
        break
    else:
        print("Chatbot: Sorry, I didn't understand that.")
