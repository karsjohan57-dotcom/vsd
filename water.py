from soil import sample


def main():
    moisture = sample()
    day = 0
    print(f"day {days}: moisture is {moisture}%")

    while moisture > 20:
        moisture = sample()
        day += 1
        print(f"day {days}: moisture is {moisture}%")

    print("Time to Water!")


main()