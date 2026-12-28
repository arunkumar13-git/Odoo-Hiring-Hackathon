"""Day 4 - Exercise 1: Even or Odd."""


def main() -> None:
    """Read an integer and determine whether it is even or odd."""
    number = int(input("Enter an integer: "))

    if number % 2 == 0:
        print(f"{number} is Even.")
    else:
        print(f"{number} is Odd.")


if __name__ == "__main__":
    main()
