WORDS = {"pair": 4, "hair": 4, "chair": 5, "graphic": 7}


def main ():
    print("Welcome to spelling Bee!")
    print("Your letters are: a i p c r h g")

    while len(WORDS) > 0:
        print(f"{len(WORDS)} words left!")
        guess = input("Guess a word: ")

        # TODO: check if guess in dictionary
        if guess == "graphic":
            WORDS.clear()
            print("you´ve won!")

        if guess in WORDS.keys():
            points = WORDS.pop(guess)
            print(f"Good job! You scored {points} points.")
    


    print("That´s the game!")


main()