def chatbot():
    """
    Rule-based chatbot using if-else statements
    Handles multiple intents with simple pattern matching
    """
    print("🤖 Hello! I'm your friendly chatbot. Type 'quit' or 'exit' to end our conversation.")
    print("You can ask me about greetings, weather, time, jokes, or just chat!")
    print("-" * 60)
    
    while True:
        # Get user input and convert to lowercase for easier matching
        user_input = input("\nYou: ").lower().strip()
        
        # Exit conditions
        if user_input in ['quit', 'exit', 'bye', 'goodbye']:
            print("🤖 Goodbye! Have a great day! 👋")
            break
        
        # Handle empty input
        elif user_input == "":
            print("🤖 Please say something! I'm here to chat.")
        
        # Greeting responses
        elif any(word in user_input for word in ['hello', 'hi', 'hey', 'greetings']):
            print("🤖 Hello there! How can I help you today?")
        
        # Weather related queries
        elif any(word in user_input for word in ['weather', 'rain', 'sunny', 'temperature']):
            print("🤖 I'm not connected to weather services, but I hope it's nice where you are! ☀️")
        
        # Time related queries
        elif any(word in user_input for word in ['time', 'clock', 'hour', 'minute']):
            print("🤖 I don't have access to real-time data, but you can check your device's clock! ⏰")
        
        # How are you responses
        elif any(phrase in user_input for phrase in ['how are you', 'how do you do', 'how are things']):
            print("🤖 I'm doing great, thanks for asking! I'm ready to chat. How are you?")
        
        # Name related queries
        elif any(word in user_input for word in ['name', 'called']):
            if 'your' in user_input or 'you' in user_input:
                print("🤖 I'm just a simple chatbot created to help and chat with you!")
            else:
                print("🤖 What's your name? I'd love to know!")
        
        # Jokes
        elif any(word in user_input for word in ['joke', 'funny', 'laugh']):
            print("🤖 Why don't scientists trust atoms? Because they make up everything! 😄")
        
        # Help requests
        elif any(word in user_input for word in ['help', 'assist', 'support']):
            print("🤖 I can chat about various topics! Try asking about weather, time, jokes, or just say hello!")
        
        # Age related
        elif any(word in user_input for word in ['age', 'old', 'years']):
            print("🤖 I'm as old as this conversation! I was just created to chat with you. 🎂")
        
        # Compliments
        elif any(word in user_input for word in ['good', 'great', 'awesome', 'cool', 'nice']):
            print("🤖 Thank you! That's very kind of you to say. You seem pretty great yourself! 😊")
        
        # Favorite things
        elif 'favorite' in user_input or 'favourite' in user_input:
            print("🤖 My favorite thing is having conversations with people like you! What about you?")
        
        # Thank you responses
        elif any(word in user_input for word in ['thank', 'thanks']):
            print("🤖 You're very welcome! Happy to help and chat anytime! 😊")
        
        # Questions about the bot
        elif any(word in user_input for word in ['what are you', 'who are you', 'tell me about yourself']):
            print("🤖 I'm a rule-based chatbot built with Python! I use if-else statements to respond to different types of messages.")
        
        # Programming related
        elif any(word in user_input for word in ['python', 'code', 'programming', 'developer']):
            print("🤖 I love Python! It's the language I'm written in. Are you learning programming too?")
        
        # Negative expressions
        elif any(word in user_input for word in ['sad', 'bad', 'terrible', 'awful']):
            print("🤖 I'm sorry to hear that. Is there anything I can do to help cheer you up? Maybe a joke?")
        
        # Default response for unrecognized input
        else:
            responses = [
                "🤖 That's interesting! Can you tell me more?",
                "🤖 I'm not sure I understand completely, but I'm listening!",
                "🤖 Hmm, that's something new for me to think about!",
                "🤖 Could you rephrase that? I'd love to understand better!",
                "🤖 That's a unique way to put it! What do you mean exactly?"
            ]
            # Simple way to vary responses
            import random
            print(random.choice(responses))

if __name__ == "__main__":
    chatbot()
