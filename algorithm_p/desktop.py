"""Optional Tkinter desktop application."""

import tkinter as tk
from tkinter import messagebox

from .engine import TradingEngine


def run() -> None:
    try:
        root = tk.Tk()
    except tk.TclError as exc:
        raise RuntimeError("A graphical desktop session is required") from exc

    root.title("Algorithm-p")
    root.geometry("520x320")
    root.resizable(False, False)

    tk.Label(root, text="Prices (comma-separated)").pack(pady=(20, 5))
    prices_entry = tk.Entry(root, width=60)
    prices_entry.pack()

    tk.Label(root, text="Capital").pack(pady=(10, 5))
    capital_entry = tk.Entry(root, width=20)
    capital_entry.insert(0, "10000")
    capital_entry.pack()

    result = tk.Label(root, text="Enter prices and calculate", justify="left")
    result.pack(pady=20)

    def calculate() -> None:
        try:
            prices = [float(value.strip()) for value in prices_entry.get().split(",")]
            engine = TradingEngine(capital=float(capital_entry.get()))
            decision = engine.decide(prices)
            result.config(
                text=(
                    f"{decision.side.value}\n"
                    f"Quantity: {decision.quantity}\n"
                    f"Reason: {decision.reason}"
                )
            )
        except (TypeError, ValueError) as exc:
            messagebox.showerror("Invalid input", str(exc))

    tk.Button(root, text="Calculate", command=calculate).pack()
    root.mainloop()


if __name__ == "__main__":
    run()
