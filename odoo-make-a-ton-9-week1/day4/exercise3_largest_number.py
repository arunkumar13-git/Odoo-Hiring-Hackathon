"""Day 4 - Exercise 3: Largest of Three Numbers."""


def main() -> None:
    """Read three numbers and display the largest, handling equal values."""
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    c = float(input("Enter third number: "))

    if a == b == c:
        print(f"All three numbers are equal ({a}).")
    elif a >= b and a >= c:
        print(f"The largest number is {a}.")
    elif b >= a and b >= c:
        print(f"The largest number is {b}.")
    else:
        print(f"The largest number is {c}.")


if __name__ == "__main__":
    main()
