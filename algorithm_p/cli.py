"""Command-line interface for desktop and server environments."""

import argparse
import json

from .engine import TradingEngine


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="algorithm-p")
    parser.add_argument("prices", nargs="+", type=float)
    parser.add_argument("--symbol", default="ASSET")
    parser.add_argument("--capital", type=float, default=10_000)
    parser.add_argument("--risk", type=float, default=1.0)
    parser.add_argument("--short", type=int, default=3)
    parser.add_argument("--long", type=int, default=5)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    engine = TradingEngine(
        short_period=args.short,
        long_period=args.long,
        capital=args.capital,
        risk_percent=args.risk,
    )
    decision = engine.decide(args.prices, args.symbol)
    print(json.dumps(decision.as_dict(), indent=2))


if __name__ == "__main__":
    main()
