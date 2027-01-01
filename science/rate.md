# The positive throughput below threshold

[Model](README.md) · [Interval certificate](intervals.md) · [At and above threshold](transition.md)

Fix 0 < α < λ. For z positive define

```math
\phi(z)=-\ln(1-p+pe^{-z}),\quad
t=\ln\frac{p}{e^{-\alpha}-1+p},\quad r=\alpha/t.
```

The strictly concave increasing function φ starts at zero with slope p, and φ(t) = α. Hence x = φ′(t) satisfies 0 < x < r < p. This strict inequality supplies a finite restrictive interval and slack for slightly slower schedules.

## Locate the restrictive interval

For a fractional arrival rate y strictly between zero and p write

```math
D(y\Vert p)=y\ln(y/p)+(1-y)\ln((1-y)/(1-p)).
```

The binomial lower-tail exponent for a service interval of length approximately sL and proposed rate r is

```math
(1+s)D\left(\frac{rs}{1+s}\middle\Vert p\right).
```

This quantity is at least α for every positive s. Indeed D(y‖p) is the maximum over z ≥ 0 of φ(z)−zy, by differentiation, and inserting t gives the lower bound α after multiplication by 1+s. Equality holds at s = x/(r−x), where the maximizing derivative condition is exactly φ′(t) = x.

Fix that s and set m = floor(sL), M = L+m−1. For any fixed y between x and p, the probability of exactly floor(My) arrivals on one arm is

```math
\exp\{-M D(y\Vert p)+O(\ln M)\},
```

by the factorial formula and Stirling's estimate. Since D decreases strictly on this interval, multiplying that probability by n gives a quantity growing exponentially in L. Independence implies that with probability tending to one some arm has at most My arrivals. Even on the exceptional event the interval can serve at most m times. The [interval bound](intervals.md) therefore gives limiting upper rate at most (1+s)y/s. Let y decrease to x to obtain r.

## Spread requests evenly

Choose any rate ρ strictly between zero and r. Starting at slot L, attempt service whenever the integer part of ρ times the elapsed slot count increases. Every interval of d+1 slots has at most ρd+2 attempts. Use the oldest available packet on every success.

At a skip in slot v the [certificate](intervals.md) gives one arm and an interval beginning d slots earlier with at most ρd+2 arrivals over L+d trials. All possible left service endpoints occur at or after L. Take a union bound over deterministic integer d and all arms. This avoids conditioning a binomial law on a random choice of past successes.

Choose z slightly larger than t, so φ(z) > α and φ(z) > ρz by continuity. Markov's inequality applied to the exponential of minus z times the arrival count bounds the chance of a skip at any designated slot by

```math
n e^{2z-L\phi(z)}
\sum_{d\ge0}e^{-d(\phi(z)-\rho z)}
=O\left(e^{-L(\phi(z)-\alpha)}\right).
```

This is uniform in the number of previous services. The expected fraction of designated slots lost vanishes with L. Thus the limiting lower rate is at least ρ for each such choice, proving the [first limit](README.md).

As α decreases to zero, the secant slope r tends to p. As α increases to λ, t diverges and r tends to zero. Each fixed subcritical system has almost certain simultaneous recent arrivals in the limit. Its service rate is instead determined by a whole interval of possible consumption.
