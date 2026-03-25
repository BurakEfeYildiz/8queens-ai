# 8queens-ai

Python implementation of the 8 queens problem using hill climbing with random restart.

## Files

- `main_tr.py`: Turkish comments and Turkish console output
- `main_en.py`: English comments and English console output
- `main.py`: Original version kept as-is

## What it does

- Represents the board with one queen per column
- Counts row and diagonal conflicts
- Chooses the best neighbor at each step
- Uses random restart when stuck in a local minimum
- Runs the solver 10 times and prints move, restart, and timing averages

## Run

```bash
python3 main_tr.py
python3 main_en.py
```
