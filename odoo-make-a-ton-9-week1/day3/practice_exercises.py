"""Day 3 - 10 Beginner-Friendly Python Practice Exercises."""


def exercise_1_student_details() -> None:
    """1. Display student details."""
    name = input("Enter student name: ")
    roll_no = int(input("Enter roll number: "))
    branch = input("Enter branch (e.g., CSE): ")
    print(f"Student: {name} | Roll No: {roll_no} | Branch: {branch}")


def exercise_2_add_two_numbers() -> None:
    """2. Add two numbers."""
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print(f"Sum = {num1 + num2}")


def exercise_3_average_three_marks() -> None:
    """3. Calculate the average of three marks."""
    m1 = float(input("Enter mark 1: "))
    m2 = float(input("Enter mark 2: "))
    m3 = float(input("Enter mark 3: "))
    avg = (m1 + m2 + m3) / 3
    print(f"Average Marks = {avg:.2f}")


def exercise_4_celsius_to_fahrenheit() -> None:
    """4. Convert Celsius to Fahrenheit."""
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{celsius} C = {fahrenheit:.2f} F")


def exercise_5_rectangle_area() -> None:
    """5. Calculate the area of a rectangle."""
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    area = length * width
    print(f"Area of Rectangle = {area:.2f}")


def exercise_6_simple_interest() -> None:
    """6. Calculate simple interest."""
    principal = float(input("Enter principal amount: "))
    rate = float(input("Enter annual rate of interest (%): "))
    time = float(input("Enter time (in years): "))
    si = (principal * rate * time) / 100
    print(f"Simple Interest = {si:.2f}")


def exercise_7_km_to_metres() -> None:
    """7. Convert kilometres to metres."""
    km = float(input("Enter distance in kilometres: "))
    metres = km * 1000
    print(f"{km} km = {metres} m")


def exercise_8_shopping_bill() -> None:
    """8. Calculate a shopping bill."""
    item = input("Enter item name: ")
    price = float(input("Enter unit price: "))
    quantity = int(input("Enter quantity: "))
    total = price * quantity
    print(f"Item: {item} | Quantity: {quantity} | Total Bill = {total:.2f}")


def exercise_9_swap_variables() -> None:
    """9. Swap two variables."""
    a = input("Enter value of a: ")
    b = input("Enter value of b: ")
    print(f"Before swap: a = {a}, b = {b}")
    a, b = b, a
    print(f"After swap : a = {a}, b = {b}")


def exercise_10_student_percentage() -> None:
    """10. Calculate student percentage."""
    obtained = float(input("Enter obtained marks: "))
    total = float(input("Enter total maximum marks: "))
    if total <= 0:
        print("Total marks must be greater than 0.")
        return
    percentage = (obtained / total) * 100
    print(f"Percentage = {percentage:.2f}%")


EXERCISES = {
    "1": ("Display student details", exercise_1_student_details),
    "2": ("Add two numbers", exercise_2_add_two_numbers),
    "3": ("Calculate the average of three marks", exercise_3_average_three_marks),
    "4": ("Convert Celsius to Fahrenheit", exercise_4_celsius_to_fahrenheit),
    "5": ("Calculate the area of a rectangle", exercise_5_rectangle_area),
    "6": ("Calculate simple interest", exercise_6_simple_interest),
    "7": ("Convert kilometres to metres", exercise_7_km_to_metres),
    "8": ("Calculate a shopping bill", exercise_8_shopping_bill),
    "9": ("Swap two variables", exercise_9_swap_variables),
    "10": ("Calculate student percentage", exercise_10_student_percentage),
}


def main() -> None:
    """Display menu and run selected Day 3 practice exercise."""
    while True:
        print("\n" + "=" * 50)
        print("DAY 3 - PYTHON PRACTICE EXERCISES")
        print("=" * 50)
        for key, (title, _) in EXERCISES.items():
            print(f"  {key:>2}. {title}")
        print("   0. Exit")

        choice = input("\nChoose an exercise (0-10): ").strip()
        if choice == "0":
            print("Exiting Day 3 practice exercises.")
            break
        if choice in EXERCISES:
            title, func = EXERCISES[choice]
            print(f"\n--- {title} ---")
            func()
        else:
            print("Invalid choice. Please enter a number between 0 and 10.")


if __name__ == "__main__":
    main()
