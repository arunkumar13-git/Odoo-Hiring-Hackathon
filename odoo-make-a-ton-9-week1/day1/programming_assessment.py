"""Day 1 - Baseline Programming Assessment (15 Questions)."""

from datetime import datetime
from pathlib import Path


QUESTIONS = [
    # --- BEGINNER (5 Questions) ---
    {
        "id": 1,
        "level": "Beginner",
        "type": "MCQ",
        "prompt": (
            "Which data type is returned by the input() function in Python?\n"
            "A) int\n"
            "B) float\n"
            "C) str\n"
            "D) bool"
        ),
        "answer": "C",
    },
    {
        "id": 2,
        "level": "Beginner",
        "type": "MCQ",
        "prompt": (
            "What is the result of 17 // 5 in Python?\n"
            "A) 3.4\n"
            "B) 3\n"
            "C) 2\n"
            "D) 4"
        ),
        "answer": "B",
    },
    {
        "id": 3,
        "level": "Beginner",
        "type": "Predict Output",
        "prompt": (
            "Predict the output of the following code:\n"
            "x = 10\n"
            "y = 3\n"
            "print(x % y)"
        ),
        "answer": "1",
    },
    {
        "id": 4,
        "level": "Beginner",
        "type": "MCQ",
        "prompt": (
            "Which keyword is used to define a function in Python?\n"
            "A) func\n"
            "B) function\n"
            "C) define\n"
            "D) def"
        ),
        "answer": "D",
    },
    {
        "id": 5,
        "level": "Beginner",
        "type": "Predict Output",
        "prompt": (
            "Predict the output of the following code:\n"
            "name = 'Odoo'\n"
            "print(type(name).__name__)"
        ),
        "answer": "str",
    },
    # --- INTERMEDIATE (5 Questions) ---
    {
        "id": 6,
        "level": "Intermediate",
        "type": "Predict Output",
        "prompt": (
            "Predict the output of the following code:\n"
            "nums = [2, 4, 6, 8]\n"
            "print(nums[1] + nums[-1])"
        ),
        "answer": "12",
    },
    {
        "id": 7,
        "level": "Intermediate",
        "type": "Predict Output",
        "prompt": (
            "Predict the output of the following code:\n"
            "total = 0\n"
            "for i in range(1, 5):\n"
            "    total += i\n"
            "print(total)"
        ),
        "answer": "10",
    },
    {
        "id": 8,
        "level": "Intermediate",
        "type": "MCQ",
        "prompt": (
            "What will this code print?\n"
            "score = 75\n"
            "if score >= 90:\n"
            "    print('A')\n"
            "elif score >= 70:\n"
            "    print('B')\n"
            "else:\n"
            "    print('C')\n"
            "A) A\n"
            "B) B\n"
            "C) C\n"
            "D) Error"
        ),
        "answer": "B",
    },
    {
        "id": 9,
        "level": "Intermediate",
        "type": "Predict Output",
        "prompt": (
            "Predict the output of the following code:\n"
            "count = 3\n"
            "while count > 0:\n"
            "    count -= 1\n"
            "print(count)"
        ),
        "answer": "0",
    },
    {
        "id": 10,
        "level": "Intermediate",
        "type": "MCQ",
        "prompt": (
            "What is the output of:\n"
            "def add(a, b=5):\n"
            "    return a + b\n"
            "print(add(3))\n"
            "A) 3\n"
            "B) 5\n"
            "C) 8\n"
            "D) TypeError"
        ),
        "answer": "C",
    },
    # --- PRACTICAL PROGRAMMING (5 Questions) ---
    {
        "id": 11,
        "level": "Practical",
        "type": "Coding",
        "prompt": (
            "Write a Python expression using variable `n` that evaluates to True "
            "if `n` is even, otherwise False.\n"
            "Example format: n + 1 == 0"
        ),
        "test_cases": [({"n": 4}, True), ({"n": 7}, False), ({"n": 0}, True)],
    },
    {
        "id": 12,
        "level": "Practical",
        "type": "Coding",
        "prompt": (
            "Write a Python expression using variables `a` and `b` that returns "
            "their average (float).\n"
            "Example format: a * b"
        ),
        "test_cases": [({"a": 10, "b": 20}, 15.0), ({"a": 5, "b": 6}, 5.5)],
    },
    {
        "id": 13,
        "level": "Practical",
        "type": "Coding",
        "prompt": (
            "Write a Python expression using list `nums` that returns the sum "
            "of all elements in `nums`."
        ),
        "test_cases": [({"nums": [1, 2, 3, 4]}, 10), ({"nums": [5, 10]}, 15)],
    },
    {
        "id": 14,
        "level": "Practical",
        "type": "Coding",
        "prompt": (
            "Write a Python expression using variables `x` and `y` that evaluates "
            "to the larger value between `x` and `y`."
        ),
        "test_cases": [({"x": 12, "y": 8}, 12), ({"x": 3, "y": 9}, 9), ({"x": 5, "y": 5}, 5)],
    },
    {
        "id": 15,
        "level": "Practical",
        "type": "Coding",
        "prompt": (
            "Write a Python expression using string `text` that returns the "
            "number of characters in `text`."
        ),
        "test_cases": [({"text": "Python"}, 6), ({"text": "Odoo"}, 4)],
    },
]


def check_coding_answer(user_expr: str, test_cases: list) -> bool:
    """Evaluate a user's Python expression against test cases safely."""
    if not user_expr.strip():
        return False
    safe_builtins = {"len": len, "sum": sum, "max": max, "min": min, "abs": abs}
    for env, expected in test_cases:
        try:
            result = eval(user_expr, {"__builtins__": safe_builtins}, dict(env))
        except Exception:
            return False
        if result != expected:
            return False
    return True


def run_assessment() -> None:
    """Run the 15-question programming assessment and save results."""
    print("=" * 60)
    print("DAY 1 - PROGRAMMING BASELINE ASSESSMENT (15 QUESTIONS)")
    print("=" * 60)
    print("Instructions:")
    print("- For MCQ questions, enter A, B, C, or D.")
    print("- For Predict Output questions, enter the exact output.")
    print("- For Coding questions, enter a single valid Python expression.\n")

    score = 0
    results = []

    for q in QUESTIONS:
        print(f"Q{q['id']} [{q['level']} - {q['type']}]:")
        print(q["prompt"])
        user_answer = input("Your answer: ").strip()

        if q["type"] == "Coding":
            is_correct = check_coding_answer(user_answer, q["test_cases"])
            expected_display = "Passes all test cases"
        else:
            is_correct = user_answer.upper() == q["answer"].upper() if q["type"] == "MCQ" else user_answer == q["answer"]
            expected_display = q["answer"]

        if is_correct:
            score += 1
            print("Result: Correct!\n")
        else:
            print(f"Result: Incorrect. (Expected: {expected_display})\n")

        results.append({
            "id": q["id"],
            "level": q["level"],
            "user_answer": user_answer,
            "is_correct": is_correct,
            "expected": expected_display,
        })

    total = len(QUESTIONS)
    percentage = (score / total) * 100

    print("=" * 60)
    print("ASSESSMENT SUMMARY")
    print("=" * 60)
    print(f"Total Score: {score} / {total}")
    print(f"Percentage : {percentage:.2f}%")
    print("\nQuestion Breakdown:")
    for r in results:
        status = "CORRECT" if r["is_correct"] else "INCORRECT"
        print(f"  Q{r['id']:02d} ({r['level']}): {status} | Your answer: '{r['user_answer']}'")

    output_path = Path(__file__).parent / "programming_result.txt"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        "Day 1 - Programming Baseline Assessment Result",
        f"Timestamp: {timestamp}",
        f"Score: {score}/{total}",
        f"Percentage: {percentage:.2f}%",
        "",
        "Breakdown:",
    ]
    for r in results:
        status = "CORRECT" if r["is_correct"] else "INCORRECT"
        lines.append(
            f"Q{r['id']:02d} [{r['level']}]: {status} | Your answer: '{r['user_answer']}' | Expected: {r['expected']}"
        )

    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nResults saved to: {output_path}")


if __name__ == "__main__":
    run_assessment()
