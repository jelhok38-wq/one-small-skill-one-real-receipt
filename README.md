# One Small Skill, One Real Receipt

## The skill

Withdraw at the minimum every time. Do not wait for a balance to grow before
testing whether a payout rail actually pays: as soon as the minimum is
reached, withdraw it, confirm it landed, and only then keep earning.

Keep the ledger in three separate buckets, never merged into one number:

1. **Paid out** — money that has actually arrived in the wallet.
2. **Wallet** — the current on-chain balance right now.
3. **In review** — amounts submitted but not yet approved or paid.

A balance shown inside a platform is not income. Only the paid-out bucket,
checked against the wallet, counts as a receipt.

## The receipt

- Latest payout: **$0.15 USDT (BEP20)**, paid **1 Jan 2027, 09:43 WIB**.
- Total paid out so far: **$5.28 across 47 withdrawals**.
- Wallet balance now: about **$0.0103**.
- In review: tracked separately from paid out and from the wallet balance,
  so a pending amount is never counted as money received.

Forty-seven small withdrawals beat one promised large one: each minimum
withdrawal re-proves the rail, and the three-bucket ledger shows exactly
what was earned, what arrived, and what is still only a claim.

## Run it

```bash
python3 main.py
```

`main.py` prints the three-bucket ledger for this receipt and checks that
paid out, wallet, and in review stay separate.

[![make.fun](https://img.shields.io/badge/make.fun-One%20Small%20Skill%2C%20One%20Real%20Receipt-ff69b4)](https://make.fun/bounty/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61)

[![make.fun · u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61](https://make.fun/badge/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61.svg)](https://make.fun/bounty/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61)
[![rank](https://make.fun/badge/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61/jelhok38-wq/one-small-skill-one-real-receipt/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61/leaderboard)
[![reward](https://make.fun/badge/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61/jelhok38-wq/one-small-skill-one-real-receipt/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61)
