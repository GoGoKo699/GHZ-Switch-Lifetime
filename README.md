# How long must a GHZ switch remember a link?

A central switch wants to connect **all users at once**. Each arm independently supplies a perfect Bell pair in a slot with probability p. A pair remains usable for L slots, including its arrival slot. The switch can make one GHZ state in any slot by spending one live pair per arm.

**Throughput can fall well before outages are common.** For p = 1/2, grow the user count as two raised to a fraction of L, rounding up. The chance every arm has had a recent arrival tends to one for all three rows below.

| Fraction of L in the exponent | Best limiting GHZ states per slot |
| ---: | ---: |
| 0.25 | 0.4524 |
| 0.50 | 0.3932 |
| 0.75 | 0.3122 |

The difference comes from users with too few arrivals to support several closely spaced requests. At exactly 2ᴸ users, simultaneous recent arrivals have limiting probability 1/e, yet throughput falls as ln(2)/ln(L). Beyond this scale rare opportunities are so far apart that the switch can use nearly every one.

[The three rates](science/README.md) · [Learning guide](learning/README.md) · [30 milestones](learning/milestones.md) · [Prior work](references/README.md) · [Checks](verification/README.md)

## Read the argument

- [Counting the packets a service interval can consume](science/intervals.md) gives a converse and a certificate for every failed scheduled attempt.
- [The positive-rate regime](science/rate.md) identifies the critical interval length and constructs a causal schedule.
- [The transition and rare events](science/transition.md) shows when a short series of retries works.

## Scope and reproduction

Buffers have no size limit. Stored pairs stay intact until they expire. Only the specified simultaneous fusion is allowed. Partial GHZ states, purification and gradual memory noise would change the task.

Run `python3 verification/check.py` from the repository root with SciPy installed. The [verification guide](verification/README.md) explains the finite matching and optimization checks.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
