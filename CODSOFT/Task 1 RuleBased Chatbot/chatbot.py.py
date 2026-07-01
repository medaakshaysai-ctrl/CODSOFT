import random
import datetime

# Greeting responses
greetings = [
    "Hello! 👋 How can I help you today?",
    "Hi! Nice to meet you.",
    "Hey! What can I do for you?"
]

# Main chatbot loop
print("=" * 50)
print("        AI RULE-BASED CHATBOT")
print("=" * 50)
print("Type 'exit' to end the conversation.\n")

while True:

    user = input("You: ").lower().strip()

    # Exit
    if user == "exit":
        print("Bot: Goodbye! Have a wonderful day 😊")
        break

    # Greetings
    elif any(word in user for word in ["hi", "hello", "hey"]):
        print("Bot:", random.choice(greetings))

    # How are you
    elif "how are you" in user:
        print("Bot: I'm doing great! Thanks for asking. 😊")

    # Name
    elif "your name" in user:
        print("Bot: I am CodSoft AI Chatbot.")

    # AI
    elif "what is ai" in user or "artificial intelligence" in user:
        print("Bot: Artificial Intelligence is the simulation of human intelligence by machines.")

    # Python
    elif "python" in user:
        print("Bot: Python is a popular programming language used in AI, Web Development, Data Science, and Automation.")

    # Time
    elif "time" in user:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        print("Bot: Current Time:", current_time)

    # Date
    elif "date" in user:
        today = datetime.datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's Date:", today)

    # Thanks
    elif "thank" in user:
        print("Bot: You're welcome! 😊")

    # Help
    elif "help" in user:
        print("Bot: You can ask me about:")
        print("- AI")
        print("- Python")
        print("- Date")
        print("- Time")
        print("- My Name")

    # Goodbye
    elif any(word in user for word in ["bye", "goodbye"]):
        print("Bot: See you soon! 👋")
        break

    # Default
    else:
        print("Bot: Sorry, I don't understand that yet.")