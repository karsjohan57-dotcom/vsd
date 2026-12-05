def main():
    difficulty = input("Difficult or casual? ")
    if not (difficulty == "Difficult" or difficulty == "casual"):
        print("Enter a valid difficulty")
        return


    players = input("Multiplayer or Single-player? ")
    if not (players == "Multiplayer" or players == "Single-player"):
        print("Enter a valid number of players")
        return

    if difficulty == "Difficult" and players == "Multiplayer":
            recommend("Poker")  
    elif players == "Difficult" and players == "Single-player":
            recommend("Klondike")
    elif difficulty == "Casual" and players == "Multiplayer":
            recommend("Hearts")
    else:
          recommend("Clocke")

def recommend(game):
    print("You might like", game)


main()