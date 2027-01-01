"""Command-line entry point for a simple CSV price backtest."""

import argparse
import csv
from pathlib import Path

from .backtest import backtest_moving_average


def main() -> None:
    parser = argparse.ArgumentParser(description="Backtest a moving-average crossover")
    parser.add_argument("csv_file", type=Path, help="CSV containing a price column")
    parser.add_argument("--column", default="close")
    parser.add_argument("--fast", type=int, default=5)
    parser.add_argument("--slow", type=int, default=20)
    parser.add_argument("--cash", type=float, default=10_000)
    args = parser.parse_args()

    with args.csv_file.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        if not reader.fieldnames or args.column not in reader.fieldnames:
            raise SystemExit(f"CSV must contain a {args.column!r} column")
        prices = [float(row[args.column]) for row in reader if row[args.column]]

    result = backtest_moving_average(
        prices,
        fast_window=args.fast,
        slow_window=args.slow,
        initial_cash=args.cash,
    )
    print(f"Final value: {result.final_value:.2f}")
    print(f"Return: {result.return_pct:.2f}%")
    print(f"Trades: {len(result.trades)}")
