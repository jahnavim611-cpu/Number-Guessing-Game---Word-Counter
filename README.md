# Project 2: Number Guessing Game & Word Counter

A beginner-friendly Python terminal project with two features:

1. **Number Guessing Game** — the computer selects a number from 1 to 100. The player gets seven valid guesses and earns a score for guessing correctly.
2. **Word Counter** — reads `sample.txt`, counts total and unique words, and displays the ten most common words.

## Requirements
- Python 3.10 or newer
- VS Code or another Python editor

## How to run
1. Open this folder in VS Code.
2. Open the terminal.
3. Run:

   ```bash
   python main.py
   ```

4. Choose option 1, 2, or 3 from the menu.

Keep `sample.txt` in the same folder as `main.py` when using the word counter.

## Concepts practised
`random`, loops, functions, input validation, file handling, exception handling, string cleaning, and `collections.Counter`.

## Scoring rule
The player starts with 100 points. Each incorrect valid guess reduces the score by 10 points. Invalid inputs do not use an attempt. A correct guess wins the round; otherwise the score is 0.

## Note
The included `sample.txt` contains example text for testing. You can replace it with your own text.
