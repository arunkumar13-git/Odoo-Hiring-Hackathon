"""Day 4 - Exercise 2: Positive, Negative, or Zero."""


def main() -> None:
    """Read a number and classify it as positive, negative, or zero."""
    number = float(input("Enter a number: "))

    if number > 0:
        print(f"{number} is Positive.")
    elif number < 0:
        print(f"{number} is Negative.")
    else:
        print("The number is Zero.")


if __name__ == "__main__":
    main()
