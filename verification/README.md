# Checking short schedules and the rate formula

[Overview](../README.md) · [Interval certificate](../science/intervals.md) · [Rate proof](../science/rate.md) · [Code](check.py)

Use Python 3.10 or newer with SciPy installed. From the repository root run

```bash
python3 verification/check.py
```

Expected output

```text
All short schedules and interior rate tangencies passed.
```

The first test uses every binary arrival and request sequence of length five for each lifetime 1, 2 and 3. It checks all 3,072 pairs of sequences and lifetimes. Distinct packet assignments supply an independent feasibility test. Oldest-first processing must agree with that search, and each infeasible case must have an interval deficit.

The second test minimizes the binomial exponent independently at two arrival probabilities and three subcritical growth rates per probability. The numerical minimum must agree with α within 10⁻⁷ and the predicted rate must lie strictly between zero and p.

The script uses no external data or randomness. Finite enumeration cannot establish uniformity in the lifetime or the number of users. The [critical and rare-event arguments](../science/transition.md) use probability bounds on entire groups of attempts.
