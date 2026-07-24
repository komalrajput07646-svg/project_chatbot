# Import random module to select random jokes and quotes
import random

# Import datetime module to display current date and time
from datetime import datetime

# Main chatbot function
def chatbot():

    # Welcome message
    print("=" * 45)
    print("Welcome to Smart Python Chatbot")
    print("Type 'help' to see available commands.")
    print("Type 'bye' to exit.")
    print("=" * 45)

    # List of jokes
    jokes = ["Why do programmers prefer Python? Because it's easy to read!", "Why did the computer get cold? It forgot to close windows!", "Deebugging: Being the detective in a crime movie where you are also a criminal."]

    # List of quotes
    quotes = ["Every expert was once a beginner.", "Success comes from consistent practice.", "Keep learning, keep growing."]

    # Infinite loop to keep the chatbot running
    while True:

        # Take user input and convert it to lower case
        user = input("\nYou:").lower().strip()

        # Hello response
        if user=="hello":
            print("Bot: Hello👋 nice to meet you.")

        # Hi reponse
        elif user=="hi":
            print("Bot: Hi! How can I help you?")

        # Health response
        elif user=="how are you":
            print("Bot: I'm doing great! 😃 Thanks for asking. Hou about you?")

        # Chatbot name
        elif user=="what is your name":
            print("Bot: My name is Smart Python Bot🤖.")
        
        # About creater
        elif user=="who created you":
            print("Bot: I was created using Python.🐍")

        # Display current time
        elif user=="time":
            print("Bot: Current Time:⏰ ",datetime.now().strftime("%H:%M:%S %p"))

        # Display current date
        elif user=="date":
            print("Bot: Today:📆 ",datetime.now().strftime("%d-%m-%Y"))

        elif user=="joke":
            print("Bot: 😂",random.choice(jokes))

        elif user=="quote":
            print("Bot:",random.choice(quotes))

        # Simple calculator
        elif user=="calculator":
            try:
                a = float(input("Enter first number:"))

                op = input("Enter operator(+,-,*,/,%):")

                b = float(input("Enter secind number:"))

                if op=="+":
                    print("Result =",a + b)
                elif op=="-":
                    print("Result =",a - b)
                elif op=="*":
                    print("Result =",a * b)
                elif op=="%":
                    print("Result =",a % b)
                elif op=="/":
                    if b != 0:
                        print("Result =",a / b)
                    else:
                        print("Cannot devide by zero.")
                else:
                    print("Invalid operator.")
            
            # Handle invalid input
            except:
                print("Invalid input.❌")

        # Display available commands
        elif user=="help":
            print("""
                  Available Commands:
                  hello
                  hi
                  how are you
                  what is your name
                  who created you
                  timr
                  date
                  joke
                  quote
                  calculator
                  bye
                  """)
            
        # exit chatbot
        elif user=="bye":
            print("Bot: Goodbye!👋 Have a great day.")
            break
        else:
            print("Bot: Sorry🙏, I do not understand that command.")

# start the chatbot
chatbot()