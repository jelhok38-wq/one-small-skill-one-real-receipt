"""One small skill: cash out at the minimum, every single time."""

import os

ENTRY = (
    "Withdraw-at-Minimum: the instant a balance hits the payout floor, "
    "the agent cashes it out and logs paid, wallet, and in-review apart. "
    "Receipt: $0.15 paid 1 Jan 2027; $5.28 total across 47 payouts; "
    "wallet left at $0.0103 on purpose."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
