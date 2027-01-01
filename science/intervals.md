# A packet can pay for only one request

[Model and theorem](README.md) · [Positive rates](rate.md) · [Critical rates](transition.md)

## A bound on every policy

Let Bᵢ(u,v) count arrivals to arm i from slot u through v, treating slots before startup as empty. For any interval of service slots [s,t], every pair used there must have arrived in [s−L+1,t]. Distinct services need distinct packets on every arm. Hence the service count is bounded by

```math
\min_{1\le i\le n} B_i(s-L+1,t).
```

For an interval of m slots this minimum is stochastically bounded above by the minimum of n independent binomial variables with L+m−1 trials and success probability p. Dominate missing startup slots with independent fresh samples. Partition a long run into intervals of length m and discard the final remainder at cost at most m. Taking expectations yields

```math
R_L\le \frac{1}{m}\mathbb E\min_{1\le i\le n} X_i,\qquad
X_i\ \text{independent with law }\mathrm{Bin}(L+m-1,p).
```

Overlapping arrival histories between consecutive intervals need no independence here. One may also cap each service count by m before taking expectations.

## A certificate for skipping a request

On any chosen attempt slot fuse if possible, always taking the oldest still live packet on each arm. If an arm is empty skip the attempt on all arms. Keep all unused packets until expiry. There is no need to commit to later attempts.

Suppose arm i blocks a request at t. Then there is a slot s equal to t or to an earlier **successful** service with

```math
B_i(s-L+1,t)\le \#\{\text{successes in }[s,t)\}.
```

To see this, start with s = t. Every packet from the current window has already been consumed. If every such consumption lies at or after s, stop. Otherwise take a consumption at r strictly before s of a packet born at or after s−L+1. In particular r ≥ s−L+1. Every packet newly included by moving the left arrival boundary to r−L+1 was born no later than s−L. It was still within lifetime at r, and older than the packet actually taken there. Oldest-first service forces every such packet to have been consumed by r. Set s to r and repeat. The boundary decreases until all counted packets have been spent inside the indicated interval. Distinct packets correspond to distinct successes on this arm.

For a fixed request list on a single arm, this proves that all requests are feasible precisely when every interval contains enough arrivals after adding its lookback. At the first failure, every earlier request succeeded, so the displayed inequality certifies one packet too few. For multiple arms we only need the weaker statement in terms of actual successes.

## A short counterexample to counting occupied slots

Take L = 3, one arrival in slot 2 on one arm, and requests in slots 3 and 4. That arrival is individually eligible for both requests. Their joint interval has one arrival in slots 1 through 4 and needs two. No choice of service order can fix the shortfall. This is the event that becomes important when the number of independent arms grows.

[Exhaustive check of five-slot schedules](../verification/README.md)
