"""Day 3 - Data Types, Type Conversion, and Type Checking."""


def main() -> None:
    """Demonstrate int, float, str, bool, type(), casting, and isinstance()."""
    a = 42          # int
    b = 3.14        # float
    c = "Python"    # str
    d = False       # bool

    print("--- Using type() ---")
    print(a, "->", type(a))
    print(b, "->", type(b))
    print(c, "->", type(c))
    print(d, "->", type(d))

    print("\n--- Type Conversion (Casting) ---")
    num_str = "25"
    num_int = int(num_str)
    num_float = float(num_int)
    print(f"'{num_str}' (str) -> {num_int} (int) -> {num_float} (float)")

    price = 99.95
    price_int = int(price)  # Truncates decimal part
    price_str = str(price)
    print(f"{price} (float) -> {price_int} (int) -> '{price_str}' (str)")

    print(f"bool(1) = {bool(1)}, bool(0) = {bool(0)}, bool('') = {bool('')}")

    print("\n--- Basic Type Checking with isinstance() ---")
    print("Is a an int?  :", isinstance(a, int))
    print("Is b a float? :", isinstance(b, float))
    print("Is c a str?   :", isinstance(c, str))
    print("Is d a bool?  :", isinstance(d, bool))


if __name__ == "__main__":
    main()
