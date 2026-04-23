# Sudoku dataset generator in english and lithuanian languages

## Usage
```
python generate_sudoku_dataset.py --lang lt --easy 200 --medium 50 --hard 20 --very-hard 1 --insane 1 --inhuman 1
```
Arba
```
python generate_sudoku_dataset.py --lang lt --easy 50
```

## Output

You will get a <code>jsonl</code> dataset in root dir (sudoku_dataset.jsonl) with each line containing a json with these fields:

- puzzle: generated sudoku puzzle. "." is a unfilled tile in sudoku puzzle.
- solution: solved version of the puzzle. Used for ground-truth.
- difficulty: level of difficulty of the puzzle (available: easy, medium, hard, very-hard, insane, inhuman)
- prompt: prompt for LLM to solve the puzzle (available in lithuanian and english)


References:
-----------
- forked from https://github.com/robatron/sudoku.js

- ["Solving Every Sudoku Puzzle"][norvig-sudoku] by [Peter Norvig][norvig]
- Sudoku [generator/solver][anderson-sudoku] for Mac OS X by [Michael Anderson][anderson]
- [95 Sudoku Puzzles][95-sudokus]
- Andrew Stuart's [online Sudoku Solver][stuart-sudoku]


[norvig-sudoku]: http://norvig.com/sudoku.html
[anderson-sudoku]: https://github.com/andermic/cousins/tree/master/sudoku
[stuart-sudoku]: http://www.sudokuwiki.org/sudoku.htm
[95-sudokus]: http://magictour.free.fr/top95
[norvig]: http://norvig.com
[anderson]: https://github.com/andermic/
