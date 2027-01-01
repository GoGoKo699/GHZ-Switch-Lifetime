# From Bell links to service intervals

[Overview](../README.md) · [30 milestones](milestones.md) · [Theorem](../science/README.md) · [Checks](../verification/README.md)

## Starting point

Read John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), the author's 2018 draft, §§2.1.2–2.1.3 on quantum states and reduced states, then §2.3.1 on measurements. The switch uses both sides of a maximally entangled state. A measurement on the central halves prepares a corresponding state for the distant users.

For three arms, project the switch onto the equal positive superposition of 010 and 101. Only those two strings survive on the users' side. Each surviving term has unnormalized amplitude 1/4, so that particular result has probability 1/8. A flip on the middle user gives the standard three-party plus state. The seven other results also allow known corrections. Work through this calculation before accepting the scheduling rule that one live pair on each arm suffices.

## One packet, two apparent opportunities

Take three arms and L = 3. One arm supplies a single pair in slot 2. Each of the others supplies pairs in both slots 2 and 3. Request GHZ states in slots 3 and 4. Looking at recent arrivals alone, both requests appear possible. Try assigning a distinct pair to every use. The first arm has just one packet across the union of those requirements. A policy that waits until slot 4 changes the time of the one service it can provide.

The [interval argument](../science/intervals.md) proves that a failed scheduled service always has a witness of this kind when the oldest packets are spent first. This is the step that makes the many-user probability calculation possible.

## Suggested route

Use [M01–M10](milestones.md#background) to set up the physical resource and the queue. Use [M11–M30](milestones.md#the-argument) to derive the certificate, optimize the lower tail and check the critical retry schedule. The finite program checks short examples. For the rarest events, use the conditional probability calculation in [the transition proof](../science/transition.md) instead of a simulation that may observe no services.
