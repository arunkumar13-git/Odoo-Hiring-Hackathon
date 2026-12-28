# Day 1 – Assessment Answer Key

> **Note:** Complete `programming_assessment.py` and `logic_assessment.py` first before checking this answer key.

---

## Part A: Programming Assessment Answer Key

| Q# | Level | Answer | Explanation |
|---|---|---|---|
| 1 | Beginner | **C (str)** | `input()` always returns a string (`str`). |
| 2 | Beginner | **B (3)** | `//` performs integer (floor) division: `17 // 5 = 3`. |
| 3 | Beginner | **1** | `%` is the modulo operator (remainder): `10 % 3 = 1`. |
| 4 | Beginner | **D (def)** | Python uses `def` to define a function. |
| 5 | Beginner | **str** | `'Odoo'` is a string, so `type(name).__name__` is `str`. |
| 6 | Intermediate | **12** | `nums[1]` is `4` and `nums[-1]` is `8`; `4 + 8 = 12`. |
| 7 | Intermediate | **10** | `range(1, 5)` generates `1, 2, 3, 4`; their sum is `10`. |
| 8 | Intermediate | **B** | `75 >= 90` is False, `75 >= 70` is True, so it prints `B`. |
| 9 | Intermediate | **0** | The `while` loop decrements `count` until `count` becomes `0`. |
| 10 | Intermediate | **C (8)** | `b` defaults to `5`, so `add(3)` returns `3 + 5 = 8`. |
| 11 | Practical | `n % 2 == 0` | Even numbers leave remainder `0` when divided by `2`. |
| 12 | Practical | `(a + b) / 2` | Parentheses ensure addition happens before division. |
| 13 | Practical | `sum(nums)` | Built-in `sum()` adds all items in a numeric list. |
| 14 | Practical | `max(x, y)` (or `x if x > y else y`) | Returns the larger of `x` and `y`. |
| 15 | Practical | `len(text)` | Built-in `len()` returns the character count of a string. |

---

## Part B: Logic Assessment Answer Key

| Q# | Topic | Answer | Explanation |
|---|---|---|---|
| 1 | Number Sequence | **C (42)** | Differences increase by 2: +4, +6, +8, +10, +12 (`30 + 12 = 42`). |
| 2 | Number Sequence | **B (243)** | Each term is multiplied by 3 (`81 * 3 = 243`). |
| 3 | Number Pattern | **C (21)** | Fibonacci sequence: each term is the sum of the previous two (`8 + 13 = 21`). |
| 4 | Number Pattern | **C (35)** | All others are perfect squares (2², 3², 4², 5², 7²); 35 is not. |
| 5 | Math Reasoning | **B (80)** | 45 minutes = 0.75 hours; speed = `60 / 0.75 = 80 km/h`. |
| 6 | Math Reasoning | **C (17)** | Middle number is `48 / 3 = 16`, so numbers are `15, 16, 17`. |
| 7 | Logical Operators | **A (True)** | `False or True` evaluates to `True`. |
| 8 | Logical Operators | **B (False)** | `not True` is `False`; `True and False` is `False`; `False or False` is `False`. |
| 9 | Conditions | **B (No)** | Both conditions must be True for `AND`; marks = 38 < 40. |
| 10 | Conditions | **A (Yes)** | Window is open and system is on, so the alarm rings. |
| 11 | Pattern ID | **B (26)** | Sum of alphabet positions: D(4) + O(15) + G(7) = 26. |
| 12 | Pattern ID | **A (EV)** | First letter moves forward (A, B, C, D, E); second moves backward (Z, Y, X, W, V). |
| 13 | Problem-Solving | **B (6)** | Fill 5L -> pour into 3L (2L left) -> empty 3L -> pour 2L into 3L -> fill 5L -> pour 1L into 3L (4L left in 5L jug). |
| 14 | Problem-Solving | **B (2nd)** | Taking over the 2nd-place runner puts you in 2nd place. |
| 15 | Math Reasoning | **B (5)** | Each machine takes 5 minutes to make 1 widget, so 100 machines make 100 widgets in 5 minutes. |
