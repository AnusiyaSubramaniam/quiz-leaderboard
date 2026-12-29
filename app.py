from html import escape
from pathlib import Path
import webbrowser
from scores import read_results


def show(value):
    return f"{float(value):.2f}".rstrip("0").rstrip(".") + "%"


def build():
    # Step 1. Get the calculated results from scores.py.
    board, skipped = read_results()
    # Step 2. Make one card for each student.
    cards = []
    for position, (name, average, quizzes) in enumerate(board, 1):
        details = " · ".join(f"{escape(q)} {show(p)}" for q, p in quizzes.items())
        cards.append(f"""<article><b>{position:02}</b>
          <div><strong>{escape(name)}</strong><small>{details}</small>
          <progress value="{float(average)}" max="100" aria-label="Average"></progress></div>
          <strong>{show(average)}</strong></article>""")

    issues = "".join(
        f"<li>Line {line} · {escape(name)} / {escape(quiz)} — {escape(reason)}</li>"
        for line, name, quiz, reason in skipped
    )
    # Step 3. Insert the results into the page and save it beside this script.
    template = Path(__file__).with_name("template.html").read_text(encoding="utf8")
    page = template.format(cards="".join(cards), issues=issues,
                           count=len(board), excluded=len(skipped))
    output = Path(__file__).with_name("leaderboard.html")
    output.write_text(page, encoding="utf8")
    return output


if __name__ == "__main__":
    page = build().resolve()
    print("Leaderboard ready. If the browser does not open, open this file:")
    print(page)
    webbrowser.open(page.as_uri())
