
def pattern_one(rows):
    print("\nPattern 1: Increasing Numbers")
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end="")
        print()


def pattern_two(rows):
    print("\nPattern 2: Repeated Numbers")
    for i in range(1, rows + 1):
        for j in range(i):
            print(i, end="")
        print()


def pattern_three(rows):
    print("\nPattern 3: Inverted Numbers")
    for i in range(rows, 0, -1):
        for j in range(1, i + 1):
            print(j, end="")
        print()


def main():
    print("=" * 40)
    print("      NUMBER PATTERN GENERATOR")
    print("=" * 40)

    while True:
        try:
            rows = int(input("\nEnter number of rows (1-20): "))

            if 1 <= rows <= 20:
                break
            else:
                print("Please enter a number between 1 and 20.")

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    pattern_one(rows)
    pattern_two(rows)
    pattern_three(rows)

    print("\nPattern generation completed!")


if __name__ == "__main__":
    main()
