# Why more copies cannot replace feedback

[Task](README.md) · [Construction](protocol.md) · [Rate](rate.md)

## The cost in copies

The sole potentially negative eigenvalue in the [partial transpose](README.md#why-one-copy-fails) gives the negativity

```math
N_d=\frac{\max\{d(x-y)-1,0\}}{Z_d},
\qquad \|\rho_d^\Gamma\|_1=1+2N_d.
```

A deterministic LOCC channel conjugated by input and output partial transposes is trace preserving and completely positive. In a product Kraus expansion this just conjugates Bob's operators. It contracts the trace norm of Hermitian matrices. For a maximally entangled target of dimension $`K`$, the partial transpose of the target projector is a swap divided by $`K`$, up to local unitaries. Hölder's inequality and multiplicativity on tensor products give

```math
K F \le \|\sigma^\Gamma\|_1
\le (1+2N_d)^n .
```

This is the [logarithmic negativity bound](../references/RELATED_WORK.md). With $`K=2`$ and a fixed overlap above one half it requires at least $`\ln(2F)/\ln(1+2N_d)`$ copies when $`N_d\gt0`$. Since $`N_d=O(1/d)`$, this costs order $`d`$ or more. If $`N_d=0`$ the target is impossible. For $`K=2^s`$ it gives the rate bound $`D_d\le\log_2(1+2N_d)`$.

## A receiver that could be any of many

A state is $`k`$-extendible on Bob if it is the Alice–Bob marginal for each of $`k`$ receivers in one joint state. The normalized antisymmetric projector extends to $`d-1`$ receivers. Use the completely antisymmetric unit vector on $`d`$ systems, with amplitudes equal to permutation signs divided by $`\sqrt{d!}`$. Tracing out all but two leaves each unordered pair of distinct labels with equal weight on its antisymmetric vector. The separable components of $`R_d`$ extend to arbitrarily many receivers by copying their classical preparation labels. Mixing the extensions proves that $`k=d-1`$ works for $`\rho_d`$.

For $`n`$ copies take the product of the extensions and group the registers by receiver. Even an unbounded number of input pairs leaves the same number of possible receivers. Only the marginals are used in the argument. The protocol is never given the extension.

## A bound with receiver flags

For any qubit A and $`s\ge1`$ qubits B, let $`P_i`$ be a Bell projector on A and receiver $`i`$, tensored with the identity elsewhere. Then

```math
\left\|\sum_{i=1}^s P_i\right\|_\infty
\le \frac{s+1}{2}.
```

Indeed write $`P_{i}=V_{i} V_{i}^\dagger`$ where $`V_i`$ inserts a normalized Bell vector. Joining the $`V_i`$ as block columns reduces the norm to that of the Gram matrix with blocks $`V_i^\dagger V_j`$. The diagonal blocks are identities. For distinct indices, contracting the shared A leg gives a relabeling of one qubit times $`1/2`$, using $`(|00\rangle+|11\rangle)/\sqrt2`$. On a unit block vector of component lengths $`z_i`$, the quadratic form is bounded by $`\sum_i z_i^2+\sum_{i\ne j}z_i z_j/2\le(s+1)/2`$.

Suppose each receiver also has a success flag. Condition on the **whole** flag pattern and apply this bound to the surviving subset. Summed over its members, the excess of Bell overlap over $`1/2`$ is at most $`1/2`$. The empty subset gives zero. Averaging proves the same bound with flags of arbitrary dependence. In particular one successful receiver can have a perfect pair. Treating its postselected state as still extendible would give an incorrect bound.

## One guessed transcript

For a $`k`$-extendible input and a worst-case budget of $`b`$ reverse bits we claim

```math
F-\tfrac12\le \frac{2^b}{2k}.
```

Pad all reverse transcripts to length $`b`$ with known zeros. For each possible string $`t`$, run a separate thought experiment on the extension.

1. Alice follows the protocol, using the next guessed bit whenever Bob would reply. She broadcasts her forward messages to all receivers. On impossible histories use any valid completion of the local operations.
2. Each receiver follows Bob's rule on its own systems, with its own private outcomes and the same public randomness. It marks failure on any inconsistent reply. No receiver influences Alice or any other receiver.
3. Alice returns her prescribed qubit. Keep a receiver's success flag precisely for consistency with all of $`t`$, including padding.

Let $`\tau_t`$ be the actual two-qubit output multiplied by its branch probability and summed over histories with reverse string $`t`$. For each receiver its joint state with Alice restricted to success is exactly $`\tau_t`$. To verify this, ignore the other receivers' flags and outcomes. Their local trace-preserving operations leave the marginal unchanged. Along each compatible path all Alice and single-receiver maps and probabilities are exactly those of the original interactive protocol, including any forward decisions made after a reverse reply.

Applying the flag bound gives

```math
k\,\mathrm{Tr}[(P-I/2)\tau_t]\le 1/2.
```

Summing over strings uses $`\sum_t\tau_t=\sigma`$ and proves the claim. This argument adapts the [fixed-transcript method](../references/RELATED_WORK.md) to an overlap score with success flags. For $`F\ge0.9`$ we obtain $`b\ge\log_2[0.8(d-1)]`$, independent of the supply of input states. With no reverse bits the overlap can approach at most one half as dimension grows.
