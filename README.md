**Wordle Solver**

A Python-based Wordle solver that began as a command-line tool (WordleSolver.py) and later evolved into an interactive GUI (WordleSolveGUI).

**How It Works:**
- Enter the word you guessed in Wordle into the input field.
- Click Set to display the word across five buttons.
- Provide Wordle feedback by clicking each letter (Each click cycles through grey → yellow → green → grey).
- Click Solve to generate a list of possible solutions.
- The solver dynamically filters potential answers using Wordle’s feedback rules and a predefined list of valid Wordle words (wordle_words.txt), narrowing down the remaining possibilities after each guess.
