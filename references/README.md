# Sources and comparison

[Overview](../README.md) · [Theorem](../science/README.md) · [BibTeX](references.bib)

## Switching models

[Víctor Valls, Panagiotis Promponas and Leandros Tassiulas (2024)](https://arxiv.org/abs/2407.19903) study switch capacity with entanglement lasting one slot or until use. These two lifetime models illustrate the importance of retaining unused pairs. Here all users must participate in every request, and their number grows exponentially with a finite lifetime. The service interval and its lookback account for intermediate storage.

[Gayane Vardoyan, Saikat Guha, Philippe Nain and Don Towsley (2019)](https://arxiv.org/abs/1903.04420) analyze stochastic capacity and memory in a star switch using Markov models. This project uses a deterministic per-packet cutoff and a simultaneous request involving the entire star. The limiting calculation uses the smallest arrival count across all arms.

The related [quantum repeater memory model](https://github.com/GoGoKo699/Quantum-Repeater-Memory-Limits/tree/48fe22c5604c03384e44bf8a3889496c163e7931) concerns paths with swaps and storage noise. The switch here retains its initial links intact until fusion. The argument does not cover a design that combines some arms early.

## Tools and teaching source

The proof uses the binomial mass formula, Stirling's estimate, Markov's and Chebyshev's inequalities, and independence of arm arrivals. The oldest-first certificate, contact calculation and retry estimates are derived in the [scientific account](../science/README.md).

John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. The [learning guide](../learning/README.md) uses the author's draft for states and measurements before deriving the all-user fusion rule.

These comparisons are limited to the indicated models and results. They make no claim of exhaustive priority.
