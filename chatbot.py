def chatbot():
    responses = {
        "hello": "Hi there! How can I help you today?",
        "hi": "Hello! Hope you are having a great day.",
        "how are you": "I'm doing well, thank you!",
        "what is your name": "I'm CodeAlpha's Python Bot.",
        "bye": "Goodbye! Have a great day!"
    }

    print("--- Basic Rule-Based Chatbot ---")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").strip().lower()
        if not user_input:
            continue
        if user_input in responses:
            print(f"Bot: {responses[user_input]}")
            if user_input == "bye":
                break
        else:
            print("Bot: Sorry, I don't understand that. Try 'hello' or 'how are you'.")

if __name__ == "__main__":
    chatbot()