"""Calculate quiz rankings without changing the original CSV."""
import csv
from fractions import Fraction
from pathlib import Path

DATA = Path(__file__).with_name("results.csv")


def read_results(path=DATA):
    # DictReader lets us access each value by its column name.
    with open(path, encoding="utf-8-sig", newline="") as file:
        return rank(csv.DictReader(file))


def percentage(score, total):
    if not score:
        raise ValueError("Missing score")
    if not total:
        raise ValueError("Missing total")

    # Exact fractions avoid small rounding differences when comparing ties.
    try:
        points = Fraction(score)
        maximum = Fraction(total)
    except (ValueError, ZeroDivisionError):
        raise ValueError("Invalid number")

    if maximum <= 0:
        raise ValueError("Total must be positive")
    if points < 0 or points > maximum:
        raise ValueError(f"Score {score} outside 0 to {maximum}")
    return points * 100 / maximum


def rank(rows):
    best = {}
    skipped = []

    # Line 1 contains column headings. The first result is on line 2.
    for line, row in enumerate(rows, start=2):
        name = " ".join(row["name"].split()).title()
        quiz = row["quiz"].strip().title()
        score = (row["score"] or "").strip()
        total = (row["total"] or "").strip()
        try:
            percent = percentage(score, total)
        except ValueError as error:
            skipped.append((line, name, quiz, str(error)))
            continue

        # Example after Asha's two Math attempts: best["Asha"]["Math"] = 90
        if name not in best:
            best[name] = {}
        if quiz not in best[name] or percent > best[name][quiz]:
            best[name][quiz] = percent

    board = []
    for name, quizzes in best.items():
        average = sum(quizzes.values()) / len(quizzes)
        board.append((name, average, quizzes))

    # Negative average puts high scores first. Name breaks ties.
    board.sort(key=lambda item: (-item[1], item[0]))
    return board, skipped
