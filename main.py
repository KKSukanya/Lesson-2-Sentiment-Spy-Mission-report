from textblob import TextBlob
from colorama import Fore, init
import time

init(autoreset=True)

history = []
positive = 0
negative = 0
neutral = 0


def show_processing_animation():
    print("Analyzing", end="")
    for i in range(3):
        print(".", end="", flush=True)
        time.sleep(0.5)
    print()


def analyze_sentiment(text):
    global positive, negative, neutral

    blob = TextBlob(text)
    score = blob.sentiment.polarity

    if score > 0.25:
        sentiment = "Positive"
        positive += 1
        print(Fore.GREEN + f"Positive sentiment detected (score: {score})")

    elif score < -0.25:
        sentiment = "Negative"
        negative += 1
        print(Fore.RED + f"Negative sentiment detected (score: {score})")

    else:
        sentiment = "Neutral"
        neutral += 1
        print(Fore.YELLOW + f"Neutral sentiment detected (score: {score})")

    history.append((text, sentiment))


def execute_command(cmd):
    global history, positive, negative, neutral

    if cmd == "summary":
        print("\nMission Report:")
        print("Positive messages:", positive)
        print("Negative messages:", negative)
        print("Neutral messages:", neutral)

    elif cmd == "history":
        if not history:
            print("No conversation history.")
        else:
            for msg, sent in history:
                print(f"{msg} -> {sent}")

    elif cmd == "reset":
        history.clear()
        positive = negative = neutral = 0
        print("All data reset.")

    elif cmd == "help":
        print("\nCommands:")
        print("summary  - show sentiment summary")
        print("history  - show conversation history")
        print("reset    - reset all data")
        print("help     - show commands")
        print("exit     - end chatbot")

    else:
        print("Unknown command. Type 'help'.")


def get_valid_name():
    while True:
        name = input("Enter your name: ")
        if name.isalpha():
            return name
        else:
            print("Name should contain only letters.")


# Start chatbot
name = get_valid_name()

print(Fore.CYAN + f"\nWelcome Agent {name}")
print("Type any sentence for sentiment analysis.")
print("Type 'help' to see commands.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    elif user_input.lower() in ["summary", "history", "reset", "help"]:
        execute_command(user_input.lower())

    else:
        show_processing_animation()
        analyze_sentiment(user_input)


# Final Report
print("\nFinal Mission Report:")
print("Positive messages:", positive)
print("Negative messages:", negative)
print("Neutral messages:", neutral)

filename = f"{name}_sentiment_analysis.txt"

with open(filename, "w") as file:
    file.write("Mission Report\n\n")
    file.write(f"Positive messages: {positive}\n")
    file.write(f"Negative messages: {negative}\n")
    file.write(f"Neutral messages: {neutral}\n\n")

    file.write("Conversation History:\n")
    for msg, sent in history:
        file.write(f"{msg} -> {sent}\n")

print("Report saved to", filename)
print("Mission Complete!")