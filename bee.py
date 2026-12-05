WORDS = {"pair": 4, "hair": 4, "chair": 5, "graphic": 7}


def main():
    print("Welcome to Spelling Bee!")
    for word, points in WORDS.items():
        print(f"{word} was worth {points} points.")


main()