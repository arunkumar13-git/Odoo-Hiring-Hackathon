"""Day 4 - Exercise 4: Sum of N Natural Numbers."""


def main() -> None:
    """Calculate the sum of natural numbers from 1 to N using a loop."""
    n = int(input("Enter a positive integer N: "))

    if n < 1:
        print("Please enter a positive integer (N >= 1).")
        return

    total = 0
    for i in range(1, n + 1):
        total += i

    print(f"Sum of natural numbers from 1 to {n} = {total}")


if __name__ == "__main__":
    main()
