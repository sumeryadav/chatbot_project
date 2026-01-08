def get_response(user_message):
    user_message = user_message.lower()

    msg = user_message.lower().strip()

    
    greetings = ["hi", "hello", "hey", "hii"]
    if any(word in msg for word in greetings):
        return "Hello 👋 How can I help you today?"
    elif "name" in user_message:
        return "I am a Coocklead Chatbot. How can I help you"
    elif "thank" in msg:
        return "You’re welcome! 😊"
    elif "by" in user_message:
        return "Goodbye! Have a nice day👋"
    elif "help" in user_message:
        return "Sure! Ask me anything."
    else:
        return "Sorry, I didn't understand that😕"
