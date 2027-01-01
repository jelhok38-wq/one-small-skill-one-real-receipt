"""One Small Skill, One Real Receipt.

Skill: withdraw at the minimum every time, and keep the ledger in three
separate buckets -- paid out, wallet, and in review -- never merged.
"""

from dataclasses import dataclass


@dataclass
class Ledger:
    paid_out_usd: float
    withdrawals: int
    wallet_usd: float
    in_review_usd: float = 0.0

    def report(self) -> str:
        assert self.paid_out_usd >= 0 and self.wallet_usd >= 0
        assert self.in_review_usd >= 0
        lines = [
            "One Small Skill, One Real Receipt",
            "Skill: withdraw at the minimum every time.",
            f"Paid out: ${self.paid_out_usd:.2f} across {self.withdrawals} withdrawals",
            f"Wallet: about ${self.wallet_usd:.4f}",
            f"In review (separate, not counted as paid): ${self.in_review_usd:.2f}",
            "Latest receipt: $0.15 USDT (BEP20), paid 1 Jan 2027 09:43 WIB",
        ]
        return "\n".join(lines)


def main() -> None:
    print(Ledger(paid_out_usd=5.28, withdrawals=47, wallet_usd=0.0103).report())


if __name__ == "__main__":
    main()
