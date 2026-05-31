# Blue v Red

**CP5639 — Problem Solving and Programming | Assignment 2**  
Student: B M Nahid Hasan Adnan

## What it is

A command-line Python game where you build a Blue team and fight a computer-controlled Red team. Each round, players compete based on name-length probability — the longer your name, the better your odds. Last team standing wins.

## How to run

**Requirements:** Python 3, pandas, numpy, matplotlib

```bash
pip install pandas numpy matplotlib
python a2_blue_v_red.py
```

## Menu options

| Option | Description |
|--------|-------------|
| 1 | Play a new game |
| 2 | Show win/loss stats |
| 3 | Show data analysis (4 charts) |
| 4 | Quit |

## Project files

| File | Purpose |
|------|---------|
| `a2_blue_v_red.py` | Main game logic |
| `names.txt` | Name pool for the Red team |
| `blue_v_red_results.csv` | Round-by-round results log |
| `blue_v_red_results_starter.csv` | Starter data for analysis |

## How winning works

Each round, the probability of Blue winning is:

```
P(Blue wins) = len(blue_name) / (len(blue_name) + len(red_name))
```

Longer name = higher chance of winning that round.

## Data analysis

After playing, choose option 3 to see:
- Blue win rate overall
- Average winner name length
- Histogram of Blue player name lengths
- Win rate by name length (bar chart)
- Probability vs actual outcome (scatter)
- Cumulative win rate over all rounds (line chart)
