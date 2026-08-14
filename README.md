# Backtrader Learning Project

This is a small educational Backtrader project with both reproducible Python scripts and an interactive notebook workflow.

## Files and directories

- `main.py`: builds and runs the sample backtest from the command line.
- `strategy.py`: prints the current date and close during `next()`.
- `data/sample.csv`: deterministic local OHLCV data.
- `notebooks/01_explore_backtest.ipynb`: reuses the shared backtest setup and plots closing prices.
- `tests/`: repeatable checks for the runner and notebook structure.
- `requirements.txt`: runtime and notebook dependencies.
- `docs/`: design and implementation notes.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the scripted backtest

```bash
python main.py
```

The run should print one line per CSV bar. Since the strategy submits no orders, the starting and final portfolio values should be equal.

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## Explore interactively

```bash
jupyter notebook
```

Open `notebooks/01_explore_backtest.ipynb`. The notebook imports `create_cerebro()` from `main.py`, runs the same sample backtest, and plots the close prices. Core behavior remains in Python files so it can be tested and run without opening a notebook.

## Runtime flow

```text
CSV data → create_cerebro() → Cerebro → PrintCloseStrategy.next()
                                      ├── main.py output
                                      ├── notebook exploration
                                      └── automated tests
```
