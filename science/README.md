# The states and the two resource questions

[Overview](../README.md) · [Protocol](protocol.md) · [Lower bounds](converse.md) · [Asymptotic rate](rate.md)

## One noisy pair

Each laboratory holds a register of dimension $`d\ge 2`$. In the known basis, $`S`$ interchanges the registers and $`\Delta`$ projects onto the span of identical labels. Consider the following part of the [DiVincenzo family](../references/RELATED_WORK.md).

```math
\begin{aligned}
\Delta &= \sum_{i=0}^{d-1}|ii\rangle\langle ii|,\\
R_d &= I-xS+yd\Delta,\\
Z_d &= d[(1+y)d-x],\qquad \rho_d=R_d/Z_d .
\end{aligned}
```

We keep $`0\le x\le1`$ and $`y\ge0`$ fixed as $`d`$ grows. The trace is $`Z_d`$. Positivity follows from writing the numerator as a sum of $`(1-x)I`$, $`x(I-S)`$ and $`yd\Delta`$. These also give a preparation by mixing the completely mixed state, the uniform state on the antisymmetric subspace and a uniform pair of identical classical labels, with weights proportional to their traces. **No label revealing the component is supplied.** At $`x=1,y=1/2`$ the state is the canonical point C.

## Finite task

Alice and Bob receive $`n`$ independent copies. They have local operations, initially uncorrelated ancillary registers and classical communication (LOCC). They can use public randomness. They have no other shared entanglement, quantum channel or source oracle. They may interact in a classical protocol tree, sending unlimited forward messages from Alice and at most $`b`$ bits from Bob on every branch. Reverse choices of stopping, address or message length must be encoded. Timing carries no information. The bounds apply to finite trees and their limits at fixed budgets.

Every branch returns one qubit at each end. Score the unconditional overlap $`F=\mathrm{Tr}(P\sigma)`$ of the average output $`\sigma`$ with a specified Bell projector $`P`$. Local unitaries can change the Bell convention. A product pair can score $`1/2`$. The goal is a fixed $`1/2\lt F_\star\lt 1`$, for example 0.9.

**Theorem 1.** Uniformly on the rectangle

```math
0.99\le x\le1,\qquad 0.50\le y\le0.52,
```

one copy cannot produce an entangled two-qubit state even on a selected branch. For all sufficiently large $`d`$, any successful protocol needs $`n=\Omega(d)`$ even with unlimited feedback and $`b=\Omega(\log d)`$ even with arbitrarily many copies. A [single protocol](protocol.md) attains $`n=O(d)`$ and $`b=O(\log d)`$ together. Constants depend on the chosen fidelity. The proof for 90% provides a sufficient cutoff $`d\ge300`$.

The direction of communication matters. The [copy bound](converse.md#the-cost-in-copies) uses total entanglement available. The [feedback bound](converse.md#one-guessed-transcript) asks how many receivers could have followed the same forward messages.

## Why one copy fails

Let $`\Gamma`$ transpose Bob's register and let $`|\omega\rangle=\sum_i |ii\rangle`$ be unnormalized. Then

```math
R_d^\Gamma=I-x|\omega\rangle\langle\omega|+yd\Delta .
```

For a unit vector with coefficient matrix $`M`$ of rank at most two, $`|\mathrm{Tr}\,M|\le\sqrt{2}`$ by the sum of its singular values. The squared diagonal norm is at least $`|\mathrm{Tr}\,M|^2/d`$. The expectation of this partial transpose is therefore at least

```math
1-(x-y)|\mathrm{Tr}\,M|^2
\ \ge\ 1-2\max\{x-y,0\}.
```

This is nonnegative on the rectangle. Indeed the threshold $`x-y=1/2`$ is sharp. For $`x\ge y`$ take $`M`$ to be the orthogonal projector onto two Fourier columns divided by $`\sqrt2`$. It has constant diagonal and saturates both inequalities.

To see why rank two suffices, refine a successful LOCC branch into product Kraus maps. A negative partial-transpose expectation on the output qubits would be negative on at least one summand. Pulling the test vector back through the adjoints of Alice's map and Bob's conjugated map preserves the rank bound. Conversely a rank-two negative witness supplies the two local support projections, with conjugation on Bob. For two qubits positivity under partial transpose implies separability. These are the [standard filtering and separability criteria](../references/RELATED_WORK.md).

Along $`|\omega\rangle`$ the eigenvalue of $`R_d^\Gamma`$ is $`1-d(x-y)`$. All orthogonal directions have positive eigenvalues. This explains how a state can have a negative partial transpose while every single-copy qubit filter fails.

## Rate task

Let $`D_d(x,y)`$ denote the supremum of achievable Bell pairs per copy with unrestricted two-way LOCC. At fixed dimension take the number of independent inputs to infinity with the joint output overlap tending to one. Only then vary $`d`$. All logarithms are base two except $`\ln`$.

**Theorem 2.** For the full parameter range above,

```math
\begin{aligned}
a_d&=[(1+y)d-x]D_d(x,y),\\
\lim_{d\to\infty}a_d&=\sup_{m\ge2}a_m
\le \frac{2\max(x-y,0)}{\ln 2}.
\end{aligned}
```

Thus either the rate vanishes at every dimension on a fixed parameter ray, or it is of order $`1/d`$ at all sufficiently large dimensions. The rectangle falls in the second case. [The proof](rate.md) leaves the value of the supremum and the classification of general rays open.
