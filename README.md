# How much feedback does entanglement distillation need?

Two laboratories want one Bell pair with **90% fidelity**. They share independent noisy pairs of $`d`$-level systems. Alice can send as many classical messages as she likes. How many pairs must they spend, and how much must Bob tell Alice?

For a [region of the DiVincenzo family](science/README.md#finite-task), no filter on a single copy can produce even a weakly entangled qubit pair. Yet the two costs below are attainable together. Fidelity is the average Bell overlap, including failures.

| Resource | Optimal order | Why it is necessary |
| --- | --- | --- |
| Noisy pairs | $`\Theta(d)`$ | [Small partial-transpose negativity](science/converse.md#the-cost-in-copies) |
| Bits from Bob to Alice | $`\Theta(\log d)`$ | [Many receivers can share the same marginal](science/converse.md#a-receiver-that-could-be-any-of-many) |

The feedback bound holds even with an unlimited supply of pairs. With ten reverse bits and $`d=2049`$, for instance, the fidelity can be at most **75%**.

## What Bob tells Alice

The labs separate each label into a three-valued row and a column. They measure the column in a basis that hides its original value. When the outcomes match, the remaining rows preserve the exchange coherence needed for distillation. Alice sends her outcomes forward. Bob can now tell her **which inputs to keep**.

Matches occur with probability of order $`1/d`$. Pool them before pairing them up. Two matched pairs can then pass a [known qutrit filter](references/RELATED_WORK.md) and yield a pair of qubits. Ordinary purification raises its fidelity. The [binary implementation](science/protocol.md#local-implementation) uses order $`d\log d`$ or fewer local gates at fixed fidelity. The constants in the sufficient budget are large.

The same method gives a [limit law for the two-way rate](science/rate.md). At fixed noise parameters, if any finite dimension has positive yield, the optimal number of Bell pairs per input scales as $`1/d`$ for large dimensions. Whether the yield is positive for every state with negative partial transpose remains open.

## Reading routes

- Start with [six levels and one discarded bit](learning/README.md) or use the [30 milestones](learning/MILESTONES.md).
- Read the [precise claims](science/README.md), [protocol](science/protocol.md), [lower bounds](science/converse.md) and [rate proof](science/rate.md).
- See [earlier results and sources](references/RELATED_WORK.md) and the [verification guide](verification/README.md).

With Python and NumPy installed, run `python3 verification/check.py` from the repository root. The checks reconstruct the filters and test the feedback inequality on small systems.

## Sublinear reports leave the Bell rate unchanged

At phase-error probability 0.1 and a half-bit broadcast budget per triple the capacity remains 0.30268413473047… Bell pairs per triple. Both 0.40 and 0.48 require linear reports.

Guessing the entire incoming report preserves the unnormalized contribution of every matching branch to the Bell overlap. See also [Noisy-GHZ-Broadcast-Cost](https://github.com/GoGoKo699/Noisy-GHZ-Broadcast-Cost). The sharp one-coordinate coherence inequality controls the decay of powers of a noisy hub effect.

[Result and argument](science/sublinear-reports.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
