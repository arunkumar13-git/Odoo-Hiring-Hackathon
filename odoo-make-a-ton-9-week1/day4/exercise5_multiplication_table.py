"""Day 4 - Exercise 5: Multiplication Table."""


def main() -> None:
    """Display the multiplication table of a given number from 1 to 10."""
    number = int(input("Enter a number: "))

    print(f"Multiplication Table of {number}:")
    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")


if __name__ == "__main__":
    main()
