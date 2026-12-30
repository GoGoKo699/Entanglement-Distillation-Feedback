# Six levels and one discarded bit

[Milestones](MILESTONES.md) · [Exact model](../science/README.md) · [Overview](../README.md)

Imagine Alice and Bob each receive a six-level register. They want a Bell pair. A direct projection onto two selected labels fails even if both sides announce success. What could be gained by throwing away part of each label?

## Reading the source

Our starting point is R. Horodecki, P. Horodecki, M. Horodecki and K. Horodecki, [Quantum entanglement, arXiv version 2](https://arxiv.org/abs/quant-ph/0702225v2). The page numbers refer to the [preprint](https://arxiv.org/pdf/quant-ph/0702225).

| Sections | Idea to carry over | How it enters here |
| --- | --- | --- |
| VI.B.1 and VI.B.11, pp. 21 and 30 | Transpose one side and test filtered states | $`\Gamma`$ acts on Bob. A negative direction can require more than two basis vectors on each side. |
| XI.B, pp. 39–40 | Local operations with directed messages | One round in the review can carry many bits. We price every reverse bit. |
| XII.A–B and XII.D, pp. 41–43 | Extract and improve qubit pairs | $`f`$ is a conditional Bell overlap after filtering. $`F`$ averages over all branches of the complete protocol. |
| XII.F–H, pp. 44–45 | Hashing, bound entanglement and the negative partial transpose question | $`D_d`$ is a two-way yield at fixed input dimension. Vanishing yield as dimension grows can coexist with positive yield at every sufficiently large finite dimension. |

The review supplies the background in M01–M11. The dimension reduction, address cost and flagged converse are developed in this project. The [related work](../references/RELATED_WORK.md) identifies the prior two-qutrit construction.

## First keep three rows

For M12–M17, take $`x=1,y=1/2`$. Write each local label as a row from 0 to 2 and a bit.

| Row | Bit zero | Bit one |
| --- | --- | --- |
| 0 | 0 | 3 |
| 1 | 1 | 4 |
| 2 | 2 | 5 |

Measure the bit in the plus/minus basis at each end. Keep the row only if the signs agree. For either agreed sign, each identical-label projector contributes one quarter of its original weight after projecting both bits. Two columns feed the same row, so the total coefficient on identical labels goes from 3 to 3/2. The swap keeps its original strength. Measuring which column was occupied instead would leave the coefficient at 3.

The six-level numerator has trace 48. Each agreed sign gives the three-level numerator with trace 10.5. Together they give acceptance probability **7/16**. Neither lab has learned the row. Two accepted pairs pass the [opposite-parity test](../science/protocol.md#opposite-parities) with probability 19/441, and the singlet then has overlap 10/19. This small excess above one half can be amplified.

## Then keep the addresses

For M18–M21, imagine the same procedure on many more columns. Bob might find matches on inputs 7 and 93. Alice kept the original row registers, so two addresses suffice to specify the next filter. Waiting for both successes on two predetermined neighboring inputs would have squared a small probability. Keeping the first two successes uses a mean of $`2/p`$ inputs when the match probability is $`p`$. A hard budget also needs a rule for shortages. See the [truncation argument](../science/protocol.md#a-fixed-supply-and-a-fixed-feedback-budget).

## Why guessing the replies has a price

For M22–M27, consider five possible receivers. The six-level state allows all five to have the same marginal with Alice. If Alice hears nothing, each could use her messages. A perfect Bell pair with all five is impossible. The sum of their overlaps is at most three.

Now let Bob send a bit. In a thought experiment Alice guesses zero and each receiver marks whether it would have said zero. If only one agrees it could have a perfect pair. The useful bound is on the sum of **excesses above one half** over agreeing receivers. That sum never exceeds one half in expectation. Repeating the argument for one accounts for both possible replies. The [proof](../science/converse.md#one-guessed-transcript) handles arbitrary interaction.

M28–M30 return to the size of the registers. Replacing three rows by any fixed number lets a protocol at that smaller dimension operate on matches. The [rate theorem](../science/rate.md) makes precise how much of its yield survives.

## Sublinear reports leave the Bell rate unchanged

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§3.1 and 6.1 alongside the existing milestones. Fix a padded report and track its probability along every matching branch. Why does exponential decay of the no-report overlap absorb a sublinear report budget?

[Work through the argument](../science/sublinear-reports.md).
