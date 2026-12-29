# Quiz leaderboard

Open leaderboard.html for the saved result. To regenerate it, use Python 3.10 or later. No third-party packages, accounts or server needed.

1. Keep all files together. On Windows open this folder, type cmd in the address bar and press Enter.
2. Run `py -m unittest -v` for four tests on the supplied data and edge cases.
3. Run `py app.py` to read results.csv, write leaderboard.html and open the page. If the browser does not open automatically, double-click leaderboard.html.

On macOS/Linux replace py with python3. To try another dataset, back up results.csv first. Keep the same headers and rerun the app. Restore the original before running the sample tests.

## Rules

scores.py normalizes names, removes invalid marks and stores each student's best percentage per quiz. The mean of these percentages determines position. Ties use alphabetical order. CSV line numbers count the header as line 1. Dates do not affect retakes. The input assumes a complete five-column CSV with populated names and quizzes.

app.py fills template.html and escapes names before display. The output is a snapshot. The page does not send data anywhere.

## Assistance

ChatGPT generated the implementation, tests and documentation and ran the tests. The data reproduces the supplied assessment example.

## Windows and VS Code

Open the folder containing app.py with File > Open Folder. Press Ctrl+Shift+B to run tests and then open the page using the included build task. For the manual method use Terminal > New Terminal and run the two commands above. If py is unavailable, use python instead. This project needs no VS Code extension. Rerun after saving edits. The sample tests expect the original CSV.
