# Algorithm-p

Algorithm-p is a dependency-free Python toolkit for testing moving-average
crossover trading strategies. It also provides a portable EMA engine,
simulated broker, desktop Tkinter app, mobile-compatible HTTP JSON API,
optional serial hardware adapter, and command-line interface.

> This software does not execute real trades. It is for research and testing;
> add a licensed broker integration only after testing and regulatory review.

## Install

Python 3.11 or newer is required.

```bash
python -m pip install -e .
```

For a published package, use:

```bash
python -m pip install algorithm-p
```

For testing the GitHub release before PyPI publication is configured:

```bash
python -m pip install https://github.com/Comprehensive-Hacktechz/Algorithm-p/releases/download/v0.1.0/algorithm_p-0.1.0-py3-none-any.whl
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

For a CSV backtest, run:

```bash
algorithm-p prices.csv --column close --fast 5 --slow 20
```

For an EMA decision, pass prices directly:

```bash
algorithm-p 100 101 103 102 104 --capital 10000 --risk 1
python -m algorithm_p.desktop
python -m algorithm_p.api
```

The API listens on `http://127.0.0.1:8080`. POST a price history to `/decision`:

```json
{"prices":[100,101,103,102,104],"capital":10000,"risk_percent":1}
```

Hardware devices can implement `algorithm_p.hardware.DeviceAdapter` or use
`SerialDeviceAdapter` with a platform serial port and JSON-lines protocol.

## Test and publish

```bash
python -m pip install -e . pytest build
python -m pytest
python -m build
```

GitHub Actions tests supported Python versions and publishes tagged releases
through PyPI trusted publishing (OIDC).
