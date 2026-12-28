"""Day 3 - Variables in Python."""


def main() -> None:
    """Demonstrate integer, float, string, boolean variables, and assignment."""
    # Integer variable
    student_age = 18

    # Float variable
    cgpa = 8.75

    # String variable
    student_name = "Ananya"

    # Boolean variable
    is_enrolled = True

    print("--- Variable Values ---")
    print("Name     :", student_name)
    print("Age      :", student_age)
    print("CGPA     :", cgpa)
    print("Enrolled :", is_enrolled)

    # Variable reassignment
    student_age = 19
    cgpa = 9.0
    print("\n--- After Reassignment ---")
    print("Updated Age :", student_age)
    print("Updated CGPA:", cgpa)

    # Multiple variable assignment in one line
    x, y, z = 10, 20, 30
    print("\n--- Multiple Assignment ---")
    print(f"x = {x}, y = {y}, z = {z}")


if __name__ == "__main__":
    main()
