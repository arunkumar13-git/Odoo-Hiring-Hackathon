"""Day 1 - Baseline Logic Assessment (15 Questions)."""

from datetime import datetime
from pathlib import Path


QUESTIONS = [
    {
        "id": 1,
        "topic": "Number Sequence",
        "prompt": (
            "Find the next number in the sequence: 2, 6, 12, 20, 30, ?\n"
            "A) 36\n"
            "B) 40\n"
            "C) 42\n"
            "D) 44"
        ),
        "answer": "C",
    },
    {
        "id": 2,
        "topic": "Number Sequence",
        "prompt": (
            "Find the next number in the sequence: 3, 9, 27, 81, ?\n"
            "A) 162\n"
            "B) 243\n"
            "C) 210\n"
            "D) 324"
        ),
        "answer": "B",
    },
    {
        "id": 3,
        "topic": "Number Pattern",
        "prompt": (
            "Find the missing number: 1, 1, 2, 3, 5, 8, 13, ?\n"
            "A) 18\n"
            "B) 20\n"
            "C) 21\n"
            "D) 24"
        ),
        "answer": "C",
    },
    {
        "id": 4,
        "topic": "Number Pattern",
        "prompt": (
            "Find the odd one out: 4, 9, 16, 25, 35, 49\n"
            "A) 9\n"
            "B) 25\n"
            "C) 35\n"
            "D) 49"
        ),
        "answer": "C",
    },
    {
        "id": 5,
        "topic": "Mathematical Reasoning",
        "prompt": (
            "If a train travels 60 km in 45 minutes, what is its speed in km/h?\n"
            "A) 75\n"
            "B) 80\n"
            "C) 90\n"
            "D) 70"
        ),
        "answer": "B",
    },
    {
        "id": 6,
        "topic": "Mathematical Reasoning",
        "prompt": (
            "The sum of three consecutive integers is 48. What is the largest integer?\n"
            "A) 15\n"
            "B) 16\n"
            "C) 17\n"
            "D) 18"
        ),
        "answer": "C",
    },
    {
        "id": 7,
        "topic": "Logical Operators",
        "prompt": (
            "What is the truth value of: (True and False) or (not False)?\n"
            "A) True\n"
            "B) False"
        ),
        "answer": "A",
    },
    {
        "id": 8,
        "topic": "Logical Operators",
        "prompt": (
            "If P is True and Q is False, what is the result of: (not P) or (P and Q)?\n"
            "A) True\n"
            "B) False"
        ),
        "answer": "B",
    },
    {
        "id": 9,
        "topic": "Conditions",
        "prompt": (
            "A student passes only if attendance >= 75 AND marks >= 40.\n"
            "If attendance = 80 and marks = 38, does the student pass?\n"
            "A) Yes\n"
            "B) No"
        ),
        "answer": "B",
    },
    {
        "id": 10,
        "topic": "Conditions",
        "prompt": (
            "An alarm rings if the door is open OR the window is open, UNLESS the system is off.\n"
            "Door = closed, Window = open, System = on. Does the alarm ring?\n"
            "A) Yes\n"
            "B) No"
        ),
        "answer": "A",
    },
    {
        "id": 11,
        "topic": "Pattern Identification",
        "prompt": (
            "If CAT = 24 (3 + 1 + 20), what is DOG (4 + 15 + 7)?\n"
            "A) 25\n"
            "B) 26\n"
            "C) 27\n"
            "D) 28"
        ),
        "answer": "B",
    },
    {
        "id": 12,
        "topic": "Pattern Identification",
        "prompt": (
            "Find the next term in the pattern: AZ, BY, CX, DW, ?\n"
            "A) EV\n"
            "B) EU\n"
            "C) FV\n"
            "D) EW"
        ),
        "answer": "A",
    },
    {
        "id": 13,
        "topic": "Basic Problem-Solving",
        "prompt": (
            "You have a 3-litre jug and a 5-litre jug. What is the minimum number "
            "of steps needed to measure exactly 4 litres? (Fill/empty/pour = 1 step)\n"
            "A) 4\n"
            "B) 6\n"
            "C) 8\n"
            "D) 2"
        ),
        "answer": "B",
    },
    {
        "id": 14,
        "topic": "Basic Problem-Solving",
        "prompt": (
            "In a race, you overtake the person in 2nd place. What place are you in now?\n"
            "A) 1st\n"
            "B) 2nd\n"
            "C) 3rd\n"
            "D) 4th"
        ),
        "answer": "B",
    },
    {
        "id": 15,
        "topic": "Mathematical Reasoning",
        "prompt": (
            "If 5 machines take 5 minutes to make 5 widgets, how many minutes "
            "would 100 machines take to make 100 widgets?\n"
            "A) 1\n"
            "B) 5\n"
            "C) 20\n"
            "D) 100"
        ),
        "answer": "B",
    },
]


def run_assessment() -> None:
    """Run the 15-question logic assessment and save results."""
    print("=" * 60)
    print("DAY 1 - LOGIC BASELINE ASSESSMENT (15 QUESTIONS)")
    print("=" * 60)
    print("Instructions: Enter the option letter (A, B, C, or D) for each question.\n")

    score = 0
    results = []

    for q in QUESTIONS:
        print(f"Q{q['id']} [{q['topic']}]:")
        print(q["prompt"])
        user_answer = input("Your answer: ").strip().upper()
        is_correct = user_answer == q["answer"]

        if is_correct:
            score += 1
            print("Result: Correct!\n")
        else:
            print(f"Result: Incorrect. (Expected: {q['answer']})\n")

        results.append({
            "id": q["id"],
            "topic": q["topic"],
            "user_answer": user_answer,
            "is_correct": is_correct,
            "expected": q["answer"],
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
        print(f"  Q{r['id']:02d} ({r['topic']}): {status} | Your answer: '{r['user_answer']}'")

    output_path = Path(__file__).parent / "logic_result.txt"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        "Day 1 - Logic Baseline Assessment Result",
        f"Timestamp: {timestamp}",
        f"Score: {score}/{total}",
        f"Percentage: {percentage:.2f}%",
        "",
        "Breakdown:",
    ]
    for r in results:
        status = "CORRECT" if r["is_correct"] else "INCORRECT"
        lines.append(
            f"Q{r['id']:02d} [{r['topic']}]: {status} | Your answer: '{r['user_answer']}' | Expected: {r['expected']}"
        )

    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nResults saved to: {output_path}")


if __name__ == "__main__":
    run_assessment()
