# Algorithm-p

Algorithm-p is a dependency-free Python toolkit for testing moving-average
crossover trading strategies. It provides simple indicators, a deterministic
backtester, and a CSV command-line interface.

> This project is for research and testing. It does not place real trades or
> guarantee investment performance.

## Install

Python 3.11 or newer is required.

```bash
python -m pip install -e .
```

## Use

```python
from algorithm_p import backtest_moving_average

result = backtest_moving_average(
    [100, 101, 102, 105, 104, 108, 112],
    fast_window=2,
    slow_window=4,
)

print(result.final_value)
print(result.return_pct)
print(result.trades)
```

Run a CSV file with a `close` column:

```bash
algorithm-p prices.csv --column close --fast 5 --slow 20
```

## Test and build

```bash
python -m pip install -e . pytest build
python -m pytest
python -m build
```
