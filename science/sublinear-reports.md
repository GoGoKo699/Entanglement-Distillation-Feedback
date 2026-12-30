# Sublinear reports leave the Bell rate unchanged

**At phase-error probability 0.1 and a half-bit broadcast budget per triple the capacity remains 0.30268413473047… Bell pairs per triple. Both 0.40 and 0.48 require linear reports.**

Each of n independent GHZ triples has a hidden phase flip with probability 0.1. The hub broadcasts once using at most ⌊n/2⌋ bits. The two receivers communicate freely. Count all incoming reports to the hub, including timing and stopping, on every branch. A fixed guessed report reduces the protocol to a no-report Bell test with its matching contribution intact. The sum over b-bit guesses costs at most 2ᵇ. For each hub outcome, group computational strings by diagonal weight and follow a trace power just above one under dephasing. Smoothing one phase coordinate gives an entropy derivative estimate uniform in dimension. The resulting exponential bound on unconditional Bell overlap holds at every fixed rate above the covering and hashing rate, even for collective hub measurements. It survives b = o(n). The best rate for a prescribed positive linear report budget remains open.

## How to check the transfer

Fix a padded report and track its probability along every matching branch. Why does exponential decay of the no-report overlap absorb a sublinear report budget?

Guessing the entire incoming report preserves the unnormalized contribution of every matching branch to the Bell overlap. The sharp one-coordinate coherence inequality controls the decay of powers of a noisy hub effect. The [full proof in Noisy-GHZ-Broadcast-Cost](https://github.com/GoGoKo699/Noisy-GHZ-Broadcast-Cost/blob/main/science/sublinear-reports.md) gives the joint argument.

[Learning guide](../learning/README.md) · [Overview](../README.md)
