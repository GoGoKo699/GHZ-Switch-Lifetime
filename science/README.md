# A lifetime threshold for simultaneous fusion

[Overview](../README.md) · [Interval argument](intervals.md) · [Positive rate](rate.md) · [Transition](transition.md)

## The physical task

There are n users linked to one switch. At the beginning of each integer slot, each arm independently supplies a heralded perfect Bell pair with fixed probability p strictly between zero and one. Arrivals are independent over time as well. A pair born in slot u can be used in slots u through u+L−1 inclusive. Initially the system is empty. Memories are unlimited and noiseless within this lifetime, and both halves of each retained pair must survive.

The only service operation consumes one unaltered pair from every arm in the same slot. It produces one n-party GHZ state with certainty. For example, with each Bell pair in the standard plus state the joint state is a uniform superposition of equal binary strings at switch and users. At the switch, measure in the orthonormal basis of equal superpositions of a string and its complement, with either relative sign and one representative per complementary pair. The user state is the corresponding real basis vector. Communicating the label allows local bit and phase corrections to the desired plus GHZ state. This idealized operation includes instantaneous communication and correction. There is no intermediate fusion or processing of stored links.

At most one service per slot is possible. Heralds are known before that decision. A causal policy may wait, discard packets or fuse, with persistent demand. Let $`R_L`$ denote the supremum over policies of the lower limit, as H grows, of the expected number of services in slots 1 through H divided by H. We first take this time average at fixed L. The converse also bounds the upper limit, even with advance knowledge of the arrivals.

## Theorem

Use natural logarithms and put

```math
\lambda=-\ln(1-p),\qquad
n=\lceil e^{\alpha L}\rceil,\qquad
A_L=(1-e^{-\lambda L})^n .
```

Fix α positive. As the integer L tends to infinity the maximum throughput obeys

```math
\begin{aligned}
R_L &\longrightarrow
\frac{\alpha}{\ln\!\big(p/(e^{-\alpha}-1+p)\big)}
&& (0\lt\alpha\lt\lambda),\\
R_L &\sim \frac{\lambda}{\ln L}
&& (\alpha=\lambda),\\
R_L &\sim A_L
&& (\alpha\gt\lambda).
\end{aligned}
```

Here the symbol ∼ means ratio tending to one. The first limit lies strictly between zero and p. The last comparison retains the exact snapshot probability because small errors in its exponent can matter.

The lifetime scale is therefore ln(n)/λ. The theorem treats fixed exponential growth rates including the specified critical sequence. It makes no uniform claim about moving growth rates in a shrinking neighborhood of the threshold.

## What the snapshot misses

In slot t after the first L slots, $`A_L`$ is the probability that every arm has at least one arrival in the last L slots **before accounting for consumption**. This gives an upper bound. It tends to one below threshold even though the limiting service rate can be arbitrarily small as α approaches λ from below. One arm can supply a single live packet to many overlapping snapshots while permitting only one use.

The [interval certificate](intervals.md) counts that packet once. A [tilted lower tail](rate.md) finds the most restrictive service interval for α below λ. At equality the restrictive interval is much shorter than L, and [retries](transition.md) are needed to exploit the remaining supply.
