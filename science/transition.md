# When a single opportunity matters

[Model](README.md) · [Packet counting](intervals.md) · [Positive throughput](rate.md)

Write q = exp(−λL), the probability an arm has no arrival in an L-slot window. Let Eᵤ denote the event that every arm has at least one arrival in the window ending at u, without subtracting consumption. Use u ≥ L. At the critical growth rate nq tends to one. Then P(Eᵤ) = (1−q)ⁿ tends to exp(−1).

## Critical upper bound

Fix ε positive. Set m = floor((ln L)²), k = ceil((1+ε)λ ln L) and M = L+m−1. The log of n times the probability of exactly k arrivals on one arm in M trials satisfies

```math
\ln\!\left(n\Pr\{X=k\}\right)
\ge -\lambda(m-1)+k\ln(M/k)+k\ln\frac p{1-p}.
```

Indeed the binomial coefficient is at least (M/k) raised to k by its product formula. The right side is ελ(ln L)² plus a remainder of order ln L times ln ln L. Independence across arms shows that the probability no arm has this count is at most the exponential of minus n times that point probability, hence negligible even compared with 1/ln L.

On the remaining event the [interval bound](intervals.md) permits at most k services. Counting every slot on the exceptional event gives a throughput at most k/m plus a negligible term. Letting ε decrease to zero bounds the upper limit of $`R_L`$ ln L by λ.

## A causal policy with retries

Take the spacing and retry length

```math
D=\left\lceil(1+\epsilon)\frac{\ln L}{\lambda}\right\rceil,\qquad
h=\lfloor\sqrt{\ln L}\rfloor .
```

Starting at slot L and every D slots thereafter, allow up to h consecutive attempts. Stop each group at its first success. Always take the oldest live packets. For large L these groups are disjoint. We show that each group succeeds with probability tending to one, uniformly in the number of earlier groups.

**Step 1. A window with arrivals occurs.** Two snapshot events at separation d between 1 and L have joint probability

```math
\Pr(E_u\cap E_{u+d})=(1-2q+q e^{-\lambda d})^n.
```

For one arm the two empty windows have a union of length L+d. Subtract the square of the snapshot probability and use the derivative bound n for raising a number in [0,1] to power n. The covariance is at most nq exp(−λd). Larger separations are independent. The number of snapshots satisfying E in h consecutive slots therefore has variance O(h) and mean asymptotic to h/e. Chebyshev's inequality makes the probability of no such slot O(1/h).

**Step 2. Prior consumption rarely blocks all attempts.** Suppose the group fails despite such a snapshot at u. The [empty-arm certificate](intervals.md) has a left endpoint equal to an earlier success, since the current window contains a packet on every arm. Let k ≥ 1 be the number of successes in the certificate. They occurred in k distinct earlier groups. Even the most recent possible placement of these groups puts the first of those successes at least kD−h slots before u.

Consequently some arm had at most k arrivals in the final M = L+kD−h slots ending at u. This is a deterministic window for fixed k and u. Only windows lying within the observed time are needed. For a binomial count on such a window, use the exponential bound with parameter ln L to get

```math
\Pr\{X\le k\}
\le L^k e^{-\lambda M}
\left(1+\frac{p}{(1-p)L}\right)^M
\le C(CL)^k e^{-\lambda M}.
```

The last step follows from M/L ≤ 1+kD/L and bounded D/L. Summing over the n arms, all h candidate slots and every k ≥ 1 gives at most

```math
C h n q\, e^{\lambda h}
\sum_{k\ge1}(CL e^{-\lambda D})^k=o(1).
```

The ratio is at most C times L to power −ε, while the prefactor grows more slowly than any positive power of L. This argument takes no conditional independence of usable packets for granted.

The policy therefore achieves at least (1−o(1))/D in expected long-run rate. Send ε to zero after L grows. Together with the upper bound this gives the critical asymptotic.

## Above threshold

Now nq grows exponentially in L. Every success requires Eᵤ. Conversely, a greedy attempt in every slot certainly succeeds at u if Eᵤ holds and none of the preceding L−1 slots had a simultaneous snapshot. No packet still live could have been spent during that interval. Ignore the first 2L slots when taking the time average.

By the same two-window formula, for 1 ≤ d < L,

```math
\Pr(E_{u-d}\mid E_u)
=\left(1-\frac{q(1-e^{-\lambda d})}{1-q}\right)^n
\le e^{-pnq}.
```

A union bound gives a usable fraction at least 1−L exp(−pnq) of the snapshot probability. It tends to one, proving the last rate in the [theorem](README.md). The approximation is relative even though the throughput itself is extremely small.
