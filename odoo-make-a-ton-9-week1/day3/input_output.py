"""Day 3 - Input, Output, and Formatting in Python."""


def main() -> None:
    """Demonstrate input(), print(), multiple inputs, and f-strings."""
    # Single input
    name = input("Enter your name: ")

    # Converting numeric input
    age = int(input("Enter your age: "))

    # Multiple inputs on one line using split()
    marks_text = input("Enter two subject marks separated by a space (e.g. 85 90): ")
    m1_str, m2_str = marks_text.split()
    m1, m2 = float(m1_str), float(m2_str)

    # Output formatting with f-strings
    print(f"\nHello, {name}! You are {age} years old.")
    print(f"Your marks are {m1} and {m2}, and their average is {(m1 + m2) / 2:.2f}.")

    # Output formatting with .format() and print separators
    print("Summary -> Name: {}, Age: {}".format(name, age))
    print("Python", "Fundamentals", "Day 3", sep=" | ")


if __name__ == "__main__":
    main()
