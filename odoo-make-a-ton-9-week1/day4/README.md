# Day 4 – Conditional and Loop Exercises

## Objective
Solve five core programming exercises using `if`/`elif`/`else` conditions and `for` loops, verify them with test cases, and reflect on your learning.

## How to Run
```bash
python day4/exercise1_even_odd.py
python day4/exercise2_positive_negative.py
python day4/exercise3_largest_number.py
python day4/exercise4_sum_n_numbers.py
python day4/exercise5_multiplication_table.py
```

---

## Exercise 1: Even or Odd
- **Problem Statement:** Input an integer and determine whether it is even or odd.
- **Algorithm:**
  1. Start.
  2. Read an integer `number`.
  3. Check if `number % 2 == 0`.
  4. If true, print "`number` is Even."; otherwise, print "`number` is Odd."
  5. End.
- **Concepts Used:** `input()`, `int()`, modulo operator (`%`), `if`/`else`, f-strings.
- **Sample Input:** `14`
- **Sample Output:** `14 is Even.`
- **Explanation:** Any integer divisible by `2` with remainder `0` is even; otherwise it is odd.
- **Test Cases:**
  1. Input `14` -> Expected: `14 is Even.`
  2. Input `7` -> Expected: `7 is Odd.`
  3. Input `0` -> Expected: `0 is Even.`

---

## Exercise 2: Positive, Negative, or Zero
- **Problem Statement:** Input a number and identify whether it is positive, negative, or zero.
- **Algorithm:**
  1. Start.
  2. Read a number `number`.
  3. If `number > 0`, print "`number` is Positive."
  4. Else if `number < 0`, print "`number` is Negative."
  5. Else, print "The number is Zero."
  6. End.
- **Concepts Used:** `input()`, `float()`, `if`/`elif`/`else`, comparison operators (`>`, `<`).
- **Sample Input:** `-5.5`
- **Sample Output:** `-5.5 is Negative.`
- **Explanation:** Checks positive first, then negative; if neither is true, the number must be zero.
- **Test Cases:**
  1. Input `25` -> Expected: `25.0 is Positive.`
  2. Input `-5.5` -> Expected: `-5.5 is Negative.`
  3. Input `0` -> Expected: `The number is Zero.`

---

## Exercise 3: Largest of Three Numbers
- **Problem Statement:** Input three numbers and display the largest, handling equal numbers correctly.
- **Algorithm:**
  1. Start.
  2. Read three numbers `a`, `b`, and `c`.
  3. If `a == b == c`, print all three numbers are equal.
  4. Else if `a >= b and a >= c`, print `a` is largest.
  5. Else if `b >= a and b >= c`, print `b` is largest.
  6. Else, print `c` is largest.
  7. End.
- **Concepts Used:** `float()`, `if`/`elif`/`else`, `>=`, logical `and`, chained equality (`a == b == c`).
- **Sample Input:** `12`, `45`, `30`
- **Sample Output:** `The largest number is 45.0.`
- **Explanation:** Using `>=` ensures tied largest values (e.g. `10, 10, 5`) still return `10.0`, while `a == b == c` handles all-equal inputs cleanly.
- **Test Cases:**
  1. Input `12, 45, 30` -> Expected: `The largest number is 45.0.`
  2. Input `10, 10, 5` -> Expected: `The largest number is 10.0.`
  3. Input `7, 7, 7` -> Expected: `All three numbers are equal (7.0).`

---

## Exercise 4: Sum of N Natural Numbers
- **Problem Statement:** Input a positive integer `N` and calculate the sum from `1` to `N` using a loop.
- **Algorithm:**
  1. Start.
  2. Read integer `n`.
  3. If `n < 1`, display a validation message and stop.
  4. Initialize `total = 0`.
  5. Loop `i` from `1` to `n` (inclusive) and add `i` to `total`.
  6. Print `total`.
  7. End.
- **Concepts Used:** `int()`, `if`, `for` loop, `range(1, n + 1)`, accumulator pattern (`total += i`).
- **Sample Input:** `5`
- **Sample Output:** `Sum of natural numbers from 1 to 5 = 15`
- **Explanation:** `range(1, n + 1)` iterates from `1` through `n` inclusive, adding each value to `total`.
- **Test Cases:**
  1. Input `5` -> Expected: `Sum of natural numbers from 1 to 5 = 15`
  2. Input `1` -> Expected: `Sum of natural numbers from 1 to 1 = 1`
  3. Input `0` -> Expected: `Please enter a positive integer (N >= 1).`

---

## Exercise 5: Multiplication Table
- **Problem Statement:** Input a number and display its multiplication table from `1` to `10`.
- **Algorithm:**
  1. Start.
  2. Read integer `number`.
  3. Loop `i` from `1` to `10` (inclusive).
  4. Print `number x i = number * i`.
  5. End.
- **Concepts Used:** `int()`, `for` loop, `range(1, 11)`, multiplication (`*`), f-strings.
- **Sample Input:** `6`
- **Sample Output:**
  ```text
  Multiplication Table of 6:
  6 x 1 = 6
  ...
  6 x 10 = 60
  ```
- **Explanation:** `range(1, 11)` generates multipliers `1` to `10`, printing one formatted row per iteration.
- **Test Cases:**
  1. Input `6` -> Expected: `6 x 1 = 6` through `6 x 10 = 60`
  2. Input `0` -> Expected: `0 x 1 = 0` through `0 x 10 = 0`
  3. Input `-3` -> Expected: `-3 x 1 = -3` through `-3 x 10 = -30`
