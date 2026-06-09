import re
import json

# title
def display_title():
    print("Welcome to Sarah's International Airport")
    print("Choose some numbers and see where you end up!")
    print("***************************************")

# 1 or 2
def asia_path(decisions):
    choice = input("Do you choose ticket 1 or 2? ")

    if choice == "1":
        print("You are in Japan! こんにちは!")
        decisions.append("asia_1")
        return "win"
    
    elif choice == "2":
        print("You are in South Korea!! 안녕하세요!")
        decisions.append("asia_2")
        return "win"
    
    else:
        print("Invalid choice, you get stuck in the airport forever.")
        decisions.append("asia_invalid")
        return "lose"

# eat or shop
def europe_path(decisions):
    choice = input("Do you want ticket 3 or 4? ")

    if choice == "3":
        print("You are in England!! Hello!")
        decisions.append("europe_3")
        return "win"
    
    elif choice == "4":
        print("Oh no! Your plane landed in Antarctica! Find a helpful penguin!")
        decisions.append("europe_4")
        return "lose"
    
    else:
        print("Invalid choice, you're lost.")
        decisions.append("europe_invalid")
        return "lose"

# main
def main():
    display_title()

    while True:
        name = input("What's your name?: ")
        if re.match("^[A-Za-z]+$", name):
            break
        else:
            print("Use letters only, please.")

    decisions = []

    print("\nWelcome, " + name + "!")
    print("Let's go on a travel adventure!")

    # choices(?)
    choice = input("Asia or Europe?  ").lower()

    if choice == ("Asia").lower():
        result = asia_path(decisions)

    elif choice == ("Europe").lower():
        result = europe_path(decisions)

    else:
        print("You're arrested by airport security'.")
        decisions.append("no_choice")
        result = "lose"

    # outcomes
    outcomes = {
        "win": "You had a great trip!",
        "lose": "Maybe call your embassy?"
    }

    print(outcomes[result])

    # json
    game_data = {
        "name": name,
        "decisions": decisions,
        "result": result
    }

    with open("game_data.json", "w") as file:
        json.dump(game_data, file)


# loop
while True:
    main()
    again = input("\nGo again? (yes/no): ").lower()
    if again != "yes":
        print("Goodbye!")
        break