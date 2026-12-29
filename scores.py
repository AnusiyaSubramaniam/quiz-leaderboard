import csv
from fractions import Fraction
from pathlib import Path

DATA = Path(__file__).with_name("results.csv")


def read_results(path=DATA):
    with open(path, encoding="utf-8-sig", newline="") as file:
        return rank(csv.DictReader(file))


def rank(rows):
    best = {}
    skipped = []
    for line, row in enumerate(rows, start=2):
        name = " ".join(row["name"].split()).title()
        quiz = row["quiz"].strip().title()
        score = row["score"].strip()
        try:
            if not score:
                raise ValueError("Missing score")
            points = Fraction(score)
            total = Fraction(row["total"])
            if total <= 0:
                raise ValueError("Total must be positive")
            if points < 0 or points > total:
                raise ValueError(f"Score {score} outside 0 to {total}")
        except (ValueError, ZeroDivisionError) as error:
            skipped.append((line, name, quiz, str(error)))
            continue

        percent = points * 100 / total
        quizzes = best.setdefault(name, {})
        quizzes[quiz] = max(percent, quizzes.get(quiz, 0))

    board = []
    for name, quizzes in best.items():
        average = sum(quizzes.values()) / len(quizzes)
        board.append((name, average, quizzes))
    board.sort(key=lambda item: (-item[1], item[0]))
    return board, skipped
