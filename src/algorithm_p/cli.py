"""Command-line interface for backtests and EMA decisions."""

import argparse
import csv
import json
from pathlib import Path

from .backtest import backtest_moving_average
from .engine import TradingEngine


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="algorithm-p")
    parser.add_argument("values", nargs="+", help="CSV file or price values")
    parser.add_argument("--column", default="close")
    parser.add_argument("--symbol", default="ASSET")
    parser.add_argument("--capital", type=float, default=10_000)
    parser.add_argument("--risk", type=float, default=1.0)
    parser.add_argument("--cash", type=float, default=10_000)
    parser.add_argument("--fast", type=int, default=5)
    parser.add_argument("--slow", type=int, default=20)
    parser.add_argument("--short", type=int, default=3)
    parser.add_argument("--long", type=int, default=5)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if len(args.values) == 1:
        csv_path = Path(args.values[0])
        if csv_path.is_file():
            with csv_path.open(newline="", encoding="utf-8") as csv_file:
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
            return

    try:
        prices = [float(value) for value in args.values]
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    engine = TradingEngine(
        short_period=args.short,
        long_period=args.long,
        capital=args.capital,
        risk_percent=args.risk,
    )
    decision = engine.decide(prices, args.symbol)
    print(json.dumps(decision.as_dict(), indent=2))


if __name__ == "__main__":
    main()
