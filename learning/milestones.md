# A map of 30 milestones

[Learning guide](README.md) · [Science](../science/README.md) · [Sources](../references/README.md)

The first ten steps establish the physical assumptions and the quantity being optimized. The remaining twenty build the construction and its converse in proof order. The fourth column identifies the preceding step on this reading path.

## Background

| ID | Central question | Connection and understanding target | Builds on | Source |
| --- | --- | --- | --- | --- |
| M01 | What is on each arm? | Identify a Bell pair shared by one user and the switch. | Start | [Experiment](../science/README.md) |
| M02 | Why do equal strings appear? | Expand the product of Bell pairs in switch and user registers. | M01 | [Experiment](../science/README.md) |
| M03 | What makes the fusion deterministic? | Choose one representative of each complementary pair and both signs. | M02 | [Experiment](../science/README.md) |
| M04 | Which correction does a user apply? | Map the announced string to the zero string and remove a possible relative minus sign. | M03 | [Experiment](../science/README.md) |
| M05 | When is an arrival usable? | List all L admissible slots including the birth slot. | M04 | [Experiment](../science/README.md) |
| M06 | Which resources may accumulate? | Distinguish unlimited packet buffers from the single-service cap. | M05 | [Experiment](../science/README.md) |
| M07 | What does a policy observe? | Order arrival heralds, expiry and the service decision within one slot. | M06 | [Experiment](../science/README.md) |
| M08 | How is throughput compared? | Take the expected time average at fixed lifetime before growing the star. | M07 | [Experiment](../science/README.md) |
| M09 | What is the chance a link is empty? | Raise the single-slot failure probability to the lifetime. | M08 | [Experiment](../science/README.md) |
| M10 | Why can a snapshot mislead? | Reuse a hypothetical single packet in two successive windows and identify the conflict. | M09 | [Intervals](../science/intervals.md) |

## The argument

| ID | Central question | Connection and understanding target | Builds on | Source |
| --- | --- | --- | --- | --- |
| M11 | How far back can an interval draw? | Add exactly L−1 arrival slots to the service interval. | M10 | [Intervals](../science/intervals.md) |
| M12 | Why take the smallest arm count? | Charge every fusion to one distinct packet from each arm. | M11 | [Intervals](../science/intervals.md) |
| M13 | How are overlapping histories handled? | Use linearity of expectation on disjoint service intervals. | M12 | [Intervals](../science/intervals.md) |
| M14 | Which live pair should be spent first? | Check that taking the oldest avoids stranding a packet with an earlier deadline. | M13 | [Intervals](../science/intervals.md) |
| M15 | What proves a skip was unavoidable for the requests served so far? | Extend the left boundary to an earlier consumption and keep the spent-packet invariant. | M14 | [Intervals](../science/intervals.md) |
| M16 | What sets the empirical supply rate? | Divide proposed consumption by the length including lookback. | M15 | [Positive rate](../science/rate.md) |
| M17 | Where is the lower tail tangent? | Differentiate the negative log moment generating function and evaluate its secant slope. | M16 | [Positive rate](../science/rate.md) |
| M18 | Why is the critical interval finite? | Locate the tilted mean strictly between zero and the proposed rate. | M17 | [Positive rate](../science/rate.md) |
| M19 | What turns a rare shortfall into a typical one? | Compare one binomial point probability with the exponential arm count. | M18 | [Positive rate](../science/rate.md) |
| M20 | How can a policy balance requests? | Take increments of a rounded linear function of elapsed time. | M19 | [Positive rate](../science/rate.md) |
| M21 | How does slowing down buy slack? | Increase the tilt to improve the lifetime exponent while retaining a positive interval exponent. | M20 | [Positive rate](../science/rate.md) |
| M22 | Why do infinitely many interval lengths fit? | Sum a geometric tail at a fixed candidate endpoint. | M21 | [Positive rate](../science/rate.md) |
| M23 | What changes at equality? | Calculate the constant chance all arms have recent arrivals before consumption. | M22 | [Transition](../science/transition.md) |
| M24 | Which short interval bounds critical throughput? | Compare the binomial mass at a logarithmic count with a squared-logarithmic interval. | M23 | [Transition](../science/transition.md) |
| M25 | How long are snapshots correlated? | Evaluate the union of two overlapping empty windows. | M24 | [Transition](../science/transition.md) |
| M26 | Why are short retries enough? | Bound the variance of the snapshot count by a constant times group size. | M25 | [Transition](../science/transition.md) |
| M27 | How far apart are prior successes? | Use the single success per group to lower bound their span. | M26 | [Transition](../science/transition.md) |
| M28 | Which failures survive a retry group? | Sum consumption deficits over arms, slots and counts of previous successes. | M27 | [Transition](../science/transition.md) |
| M29 | When do opportunities become isolated? | Condition on one snapshot and bound each preceding overlapping snapshot. | M28 | [Transition](../science/transition.md) |
| M30 | Why retain the exact rare-event probability? | Divide the attainable rate by the snapshot probability before taking the limit. | M29 | [Transition](../science/transition.md) |
