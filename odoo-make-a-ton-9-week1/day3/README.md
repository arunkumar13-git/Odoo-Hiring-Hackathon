# Day 3 – Python Fundamentals

## Objective
Practise core Python concepts: variables, data types, type conversion, and input/output formatting, followed by 10 beginner-friendly practical exercises.

## Files in This Folder
- `variables.py` – Demonstrates `int`, `float`, `str`, `bool` variables and reassignment.
- `data_types.py` – Demonstrates `type()`, type conversion (`int()`, `float()`, `str()`, `bool()`), and `isinstance()`.
- `input_output.py` – Demonstrates `input()`, `print()`, multiple inputs, `.format()`, and f-strings.
- `practice_exercises.py` – Interactive program containing all 10 practical exercises.

## How to Run
```bash
python day3/variables.py
python day3/data_types.py
python day3/input_output.py
python day3/practice_exercises.py
```

---

## Practical Exercises Guide (10 Exercises)

### Exercise 1: Display Student Details
- **Problem Statement:** Accept a student's name, roll number, and branch, then display them neatly.
- **Concepts Used:** `input()`, `str`, `int`, `print()`, f-strings.
- **Sample Input:** Name: `Aarav`, Roll No: `101`, Branch: `CSE`
- **Sample Output:** `Student: Aarav | Roll No: 101 | Branch: CSE`
- **Explanation:** Reads three inputs, converts roll number to `int`, and formats the output using an f-string.

### Exercise 2: Add Two Numbers
- **Problem Statement:** Read two numbers from the user and print their sum.
- **Concepts Used:** `input()`, `float()`, `+` operator, f-strings.
- **Sample Input:** `12.5`, `7.5`
- **Sample Output:** `Sum = 20.0`
- **Explanation:** Converts string inputs to `float` so both integers and decimals can be added accurately.

### Exercise 3: Calculate the Average of Three Marks
- **Problem Statement:** Read three subject marks and calculate their average.
- **Concepts Used:** `float()`, arithmetic (`+`, `/`), rounding (`:.2f`).
- **Sample Input:** `80`, `90`, `85`
- **Sample Output:** `Average Marks = 85.00`
- **Explanation:** Adds the three marks inside parentheses and divides by `3`.

### Exercise 4: Convert Celsius to Fahrenheit
- **Problem Statement:** Convert a temperature from Celsius to Fahrenheit using $F = (C \times 9/5) + 32$.
- **Concepts Used:** `float()`, arithmetic operators, f-strings.
- **Sample Input:** `25`
- **Sample Output:** `25.0 C = 77.00 F`
- **Explanation:** Applies the standard temperature conversion formula and formats to 2 decimal places.

### Exercise 5: Calculate the Area of a Rectangle
- **Problem Statement:** Read the length and width of a rectangle and compute its area.
- **Concepts Used:** `float()`, multiplication (`*`), f-strings.
- **Sample Input:** Length: `10`, Width: `5`
- **Sample Output:** `Area of Rectangle = 50.00`
- **Explanation:** Multiplies `length * width` to find the area.

### Exercise 6: Calculate Simple Interest
- **Problem Statement:** Read Principal ($P$), Rate of Interest ($R$), and Time in years ($T$), then calculate Simple Interest: $SI = (P \times R \times T) / 100$.
- **Concepts Used:** `float()`, arithmetic operators, f-strings.
- **Sample Input:** `P = 1000`, `R = 5`, `T = 2`
- **Sample Output:** `Simple Interest = 100.00`
- **Explanation:** Multiplies principal, rate, and time, then divides by `100`.

### Exercise 7: Convert Kilometres to Metres
- **Problem Statement:** Read a distance in kilometres and convert it to metres ($1\text{ km} = 1000\text{ m}$).
- **Concepts Used:** `float()`, multiplication (`*`), f-strings.
- **Sample Input:** `3.5`
- **Sample Output:** `3.5 km = 3500.0 m`
- **Explanation:** Multiplies kilometres by `1000` to get metres.

### Exercise 8: Calculate a Shopping Bill
- **Problem Statement:** Read an item name, unit price, and quantity, then calculate the total bill amount.
- **Concepts Used:** `str`, `float()`, `int()`, `*` operator, f-strings.
- **Sample Input:** Item: `Notebook`, Price: `45.0`, Quantity: `4`
- **Sample Output:** `Item: Notebook | Total Bill = 180.00`
- **Explanation:** Multiplies unit price (`float`) by quantity (`int`) to compute the total cost.

### Exercise 9: Swap Two Variables
- **Problem Statement:** Read two values and swap them without losing either value.
- **Concepts Used:** Tuple unpacking (`a, b = b, a`), `input()`, f-strings.
- **Sample Input:** `a = 10`, `b = 20`
- **Sample Output:** `Before: a=10, b=20 | After: a=20, b=10`
- **Explanation:** Python supports simultaneous assignment `a, b = b, a` to swap two variables cleanly.

### Exercise 10: Calculate Student Percentage
- **Problem Statement:** Read obtained marks and total maximum marks, then calculate the percentage.
- **Concepts Used:** `float()`, division (`/`), multiplication (`*`), f-strings.
- **Sample Input:** Obtained: `425`, Total: `500`
- **Sample Output:** `Percentage = 85.00%`
- **Explanation:** Divides obtained marks by total marks and multiplies by `100`.
