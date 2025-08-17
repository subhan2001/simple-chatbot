print("🤖 Chatbot: Hello! I’m your assistant. Type 'exit' to quit.\n")

while True:
    user_input = input("You: ").lower()
    
    if user_input == "exit":
        print("🤖 Chatbot: Goodbye! 👋")
        break
    elif "hello" in user_input or "hi" in user_input:
        print("🤖 Chatbot: Hi there! How can I help you today?")
    elif "your name" in user_input:
        print("🤖 Chatbot: I am a simple rule-based chatbot!")
    elif "how are you" in user_input:
        print("🤖 Chatbot: I’m doing great, thanks for asking! 😊")
    elif "bye" in user_input:
        print("🤖 Chatbot: Bye! Have a nice day!")
        break
    else:
        print("🤖 Chatbot: Sorry, I don’t understand that yet.")
