import random
from datetime import datetime

subjects = [
    "Mumbai Indians",
    "Virat Kohli",
    "Nirmala Sitaraman",
    "The City of Mumbai",
    "A Group of Monkeys",
    "Prime Minister Modi",
    "An Auto Rickshaw Driver from Delhi"
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "declares war on",
    "eats",
    "orders",
    "celebrates"
]

places_or_things = [
    "at Red Fort",
    "in a Mumbai Local Train",
    "a Plate of Samosas",
    "inside Parliament",
    "at Ganga Ghat",
    "during an IPL Match",
    "at India Gate"
]


# Generate Headline
def generate_headline():
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {place}!"
    return headline


# Save Headline
def save_headline(headline):
    with open("headlines.txt", "a") as file:
        file.write(headline + "\n")


# View Saved Headlines
def view_headlines():
    try:
        with open("headlines.txt", "r") as file:
            data = file.read()

            if data:
                print("\n===== SAVED HEADLINES =====")
                print(data)
            else:
                print("\nNo headlines found.")

    except FileNotFoundError:
        print("\nNo saved headlines yet.")


# Generate Multiple Headlines
def multiple_headlines():
    try:
        count = int(input("How many headlines do you want? "))

        generated = set()

        while len(generated) < count:
            generated.add(generate_headline())

        print("\n===== GENERATED HEADLINES =====")

        for headline in generated:
            time = datetime.now().strftime("%d-%m-%Y %I:%M %p")
            print(f"\n[{time}]")
            print(headline)

            save = input("Save this headline? (yes/no): ").lower()

            if save == "yes":
                save_headline(f"[{time}] {headline}")

    except ValueError:
        print("Please enter a valid number.")


# Main Menu
while True:

    print("\n==============================")
    print(" FAKE NEWS HEADLINE GENERATOR ")
    print("==============================")
    print("1. Generate One Headline")
    print("2. Generate Multiple Headlines")
    print("3. View Saved Headlines")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        headline = generate_headline()
        time = datetime.now().strftime("%d-%m-%Y %I:%M %p")

        print(f"\n[{time}]")
        print(headline)

        save = input("\nSave this headline? (yes/no): ").lower()

        if save == "yes":
            save_headline(f"[{time}] {headline}")
            print("Headline Saved Successfully!")

    elif choice == "2":
        multiple_headlines()

    elif choice == "3":
        view_headlines()

    elif choice == "4":
        print("\nThanks for using Fake News Headline Generator.")
        break

    else:
        print("Invalid Choice! Please try again.")



