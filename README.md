
Overview
- This repository tracks my solutions for a 12‑day Advent‑style coding challenge. Each day has two parts and earns up to two stars. The structure below is designed to scale as more days are added.

Quick Start
- Python 3.10+ recommended
- Inputs live in `input/`
- Run a day:
  - Day 1: `python day1.py input/day1_input.txt`
  - Day 2: `python day2.py input/day2_input.txt`

Project Layout
- `day1.py`, `day2.py` - solutions for each day
- `input/day1_input.txt`, `input/day2_input.txt` - puzzle inputs
- `README.md` - this document

Progress
- Day 1 — Secret Entrance: Part 1 ✅, Part 2 ✅ 
- Day 2 — Gift Shop: Part 1 ✅, Part 2 ✅

Day 1 — Secret Entrance
Summary
- Circular dial 0–99 starting at 50
- Sequence of rotations: `L` for left (decrement), `R` for right (increment), by N clicks
- Part 1: count times the dial points to 0 after any rotation completes
- Part 2: count all times the dial points to 0 during any click, including mid‑rotation

Run
- `python day1.py input/day1_input.txt`


Day 2 — Gift Shop
Summary
- Input: a single line with comma-separated ID ranges like `a-b`
- Part 1: find IDs that are exactly two repeats of some digit sequence (e.g., `55`, `6464`, `123123`); no leading zeros
- Part 2: find IDs that are made only of some digit sequence repeated at least twice (e.g., `12341234`, `121212`, `1111111`)
- Output: sum of all invalid IDs found within the given ranges

Run
- `python day2.py input/day2_input.txt`

Day 3 — Lobby
Summary
- Input: multiple lines of digits; each line represents a bank of batteries (digits 1–9).
- Part 1: for each bank, turn on exactly two batteries (keeping their order) to form the largest possible
two-digit joltage number. Output is the sum of the maximum joltage produced by each bank

Run
- `python day3.py input/day3_input.txt`
