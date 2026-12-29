# Turning rare matches into a Bell pair

[Task and states](README.md) · [Lower bounds](converse.md) · [Rate](rate.md)

The noisy pair carries exchange coherence between distinct labels, but also a large diagonal weight. Keeping only a few computational labels preserves all the diagonal weight on those labels. Measuring a discarded index in a flat basis dilutes it. Matching the outcomes at both ends keeps the exchange coherence.

## Reducing the dimension

Fix a target dimension $`m`$ between 2 and $`d`$. Write $`h=\lfloor d/m\rfloor`$. Project each input onto the first $`mh`$ labels, viewed as $`i+mc`$ for $`0\le i\lt m`$, $`0\le c\lt h`$. Keep the row $`i`$ and measure the column $`c`$ in a common Fourier basis. Discard an out-of-range label or a mismatch. For a matched label the local map $`K`$ contracts the column with the same unit vector on both sides. With $`A=K\otimes K`$,

```math
A I A^\dagger=I,\quad A S A^\dagger=S_m,\quad
A\Delta A^\dagger=\Delta_m/h .
```

The swap commutes through the equal local maps. Each diagonal term gets a factor $`1/h^2`$, and summing over columns returns one factor of $`h`$. Thus the output and total acceptance probability are

```math
\begin{aligned}
y' &= yd/(mh),\\
\rho_{\rm out} &= \rho_m(x,y'),\\
p &= h Z_m(x,y')/Z_d(x,y).
\end{aligned}
```

For fixed $`m`$, $`p=\Theta(1/d)`$. The small upward shift from $`y`$ to $`y'`$ matters for dimensions that leave a remainder.

For a binary implementation pad the column register with unused levels to size $`H`$, the next power of two at least $`h`$. Apply Hadamards to each column bit and measure. Restricted to the occupied levels, a measurement row has squared norm $`h/H`$ and is flat. Each match gives the same normalized state as above, because the three identities hold after normalizing this row. The probability becomes $`(h/H)p`$ after summing over all $`H`$ outcomes. This costs less than a factor of two.

## Opposite parities

Use $`m=3`$ and pair up **accepted** qutrits, even if they came from distant inputs. On two qutrits Alice projects onto the two modes

```math
(|0j\rangle+|j0\rangle)/\sqrt2,\qquad j=1,2.
```

Bob uses the minus sign. Each party keeps $`j`$ as a qubit. Retain the pair if both projections succeed. This is the [Tabia–Chen–Hsieh filter](../references/RELATED_WORK.md).

Here is its action including noise. Put $`a=1-x+3y'`$ and $`B=I-xS_2+3y'\Delta_2`$. The unnormalized output from two copies of the **numerator** $`R_3`$ is

```math
\tau=\tfrac12(a B+I-x^2 S_2).
```

To derive it, regroup the product of the two local modes by input pair. The terms with both zeros in one input are $`(|00\rangle|ij\rangle-|ij\rangle|00\rangle)/2`$. They contribute $`aB/2`$. The other terms are $`(|i0\rangle|0j\rangle-|0j\rangle|i0\rangle)/2`$. They contribute $`I/2`$ from equal orderings and $`-x^2 S_2/2`$ from opposite orderings. The two groups have no cross terms because the input preserves the unordered labels in each pair.

Write $`t=\mathrm{Tr}\,\tau`$ and $`f`$ for the singlet overlap after success. Since the singlet has swap eigenvalue minus one and no identical labels,

```math
\begin{aligned}
t&=a^2-x^2+a+2,\\
2tf&=a(1+x)+1+x^2,\\
t(1/2-f)&=(a^2-2x^2-ax+1)/2 .
\end{aligned}
```

Success has probability $`t/Z_3(x,y')^2`$. Point C with no remainder gives $`19/441`$ and $`f=10/19`$. Using equal local parities would reverse the sign of the swap contribution in the second group.

For the [rectangle](README.md#finite-task) and $`d\ge300`$, we have $`0.5\le y'\le0.525`$ and $`1.5\le a\le1.585`$. The last expression increases with $`y'`$ and decreases with $`x`$. Its maximum is $`-0.0085625`$ at $`x=0.99,y'=0.525`$. Since $`4.75\le t\le5.12`$ and $`Z_3\le10.755`$, the success probability exceeds 0.04 and the overlap exceeds 0.501. The padded match probability exceeds $`1/d`$, using $`h\ge(d-2)/3`$, $`Z_3\ge10.5`$ and $`Z_d\le1.52d^2`$.

## A fixed supply and a fixed feedback budget

Rotate the successful singlet to the standard Bell state. A bilateral twirl preserves its weight $`f`$ and equalizes the other three weights to $`u=(1-f)/3`$. Pair two identical twirled states, apply a local CNOT from the first to the second at each laboratory, measure the second pair in the computational basis and keep the first if the outcomes agree. Twirl again. The two amplitude-error bits must coincide and the surviving phase bit is their phase-error parity. The acceptance probability and new Bell overlap are

```math
s(f)=(f+u)^2+4u^2,\qquad
g(f)=\frac{f^2+u^2}{s(f)}.
```

This is the [bilateral recurrence](../references/RELATED_WORK.md). On $`[1/2,1]`$ both functions are increasing, $`s\ge5/9`$ and

```math
g(f)-f=\frac{(1-f)(2f-1)(4f-1)}{9s(f)}.
```

Consequently iteration from 0.501 reaches any fixed overlap below one. For 90% use 37 levels, which pass 0.95 from this starting value.

First imagine an unlimited qutrit supply. Generate a fresh pair at each level by repeating attempts with independent lower-level outputs until success. Failed attempts are discarded. A filtered pair costs at most 50 accepted qutrit pairs in expectation. Each new level multiplies expected cost by at most $`2/(5/9)`$, by conditioning on the first attempt and restarting on failure. Thus the following deliberately loose budget suffices.

```math
M=50(18/5)^{37},\qquad
L=\lceil50M\rceil,\qquad n=64Ld .
```

1. Process the $`n`$ raw pairs independently. Alice sends her labels and range flags forward. Bob compares with his records. The number of matches has mean $`\mu\ge64L`$ and variance at most $`\mu`$. The chance of fewer than $`L`$ matches is at most $`\mu/(\mu-L)^2\le64/(63^2 L)\lt0.02`$.
2. Bob reports the first $`L`$ matching positions or declares failure. Given the positions, the retained states are independent copies of the same qutrit state. The report costs at most $`1+L\lceil\log_2 n\rceil`$ reverse bits.
3. Run the recursion, stopping if it would require more than $`L`$ qutrit pairs. This truncation costs probability at most $`M/L\le0.02`$ by Markov's inequality. Each filter or recurrence step consumes two systems and gives at most one. There are fewer than $`L`$ such steps, each requiring at most one reverse success bit after Alice sends her result.
4. On any failure return a product pair. Couple this procedure to the unlimited recursion using the same outcomes up to exhaustion. The average overlap drops by at most the total failure probability, even if costly histories were unusually good. It therefore exceeds $`0.95-0.04=0.91`$.

For other fixed targets, choose an internal overlap strictly between the target and one. Increase the two constant safety factors until the sum of failure bounds is smaller than the margin. This argument proves joint orders, with very large constants. It gives no small-device performance guarantee.

## Local implementation

For binary-encoded input labels, reversible long division by three computes the column and row with a constant-size remainder updated per input bit. Copy the answer and uncompute scratch. Erase the original label by recomputing three times the column plus the row and XORing it back. A range comparison handles the tail. Measure the column after the Hadamards. To implement the local two-qutrit filter, flag the subspace with one zero and one nonzero label without measuring their order. Reversibly extract the nonzero label and one order bit there. A Hadamard measurement of the order bit tests the requested parity.

The remaining gates are constant-size Clifford operations, measurements and classical decisions. For the twirl use bilateral Pauli randomization followed by a common uniform cyclic permutation of the three error axes, with conjugate local Clifford actions preserving the target. Alice can generate the three-way choice with a finite classical coin or an ideal rotation and send it forward.

Allow local all-to-all gates, reversible Boolean gates and clean scratch. The complete fixed-fidelity conversion uses $`O(d\log d)`$ local elementary gates and forward bits, $`O(\log d)`$ reverse bits and at most $`O(d\log d)`$ local qubits including the supplied inputs. Store candidate rows until Bob's report and scan them in order to recover selected positions. No coherent random-access memory is required. These are upper bounds with ideal local operations and supplied noisy pairs. The output is one usable pair. Preparing the source or using the output for a later task lies outside the protocol.
