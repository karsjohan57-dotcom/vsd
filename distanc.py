distances = {
    'Voyager 1': 163,
    'Voyager 2': 136,
    'Pioneer 10': 80,
    'New Horizons': 50,
    'Pioneer 11': 44
}


def main():
    for distance in distances.values():
        print(f"{distance} AU is {convert(distance)} m")


def convert(au):
    return au * 149597970700


main()

