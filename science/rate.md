# A dimension limit for the Bell yield

[Rate theorem](README.md#rate-task) · [Compression](protocol.md#reducing-the-dimension) · [Upper bound](converse.md#the-cost-in-copies)

The finite task counts reverse bits. Here classical messages in either direction are free. Fix $`x,y`$ in the full model and let $`D_d`$ denote the two-way rate. The [copy inequality](converse.md#the-cost-in-copies) gives

```math
a_d=\frac{Z_d}{d}D_d\le\frac{2\max\{x-y,0\}}{\ln 2}.
```

## Keep the matches

Use the exact Fourier version of [dimension reduction](protocol.md#reducing-the-dimension) with a fixed output size $`m`$ and $`h=\lfloor d/m\rfloor`$. Applying it separately to many independent pairs yields a fraction arbitrarily close to $`p=hZ_m(x,y')/Z_d`$ with probability tending to one. Select a fixed number just below the mean, declaring failure on shortage. The conditional state on these selected positions is a product. Applying any achievable code there proves

```math
a_d\ \ge\ \frac{mh}{d}\,[(1+y')m-x]D_m(x,y'),
\qquad y'=\frac{yd}{mh}.
```

When $`m`$ divides $`d`$ this is exactly $`a_d\ge a_m`$. It need not assert monotonicity at consecutive dimensions. The remainder shifts the input parameter in the small problem.

## Removing the remainder

Only lower semicontinuity at **fixed** $`m`$ is needed. Here is the operational argument. Choose a strictly achievable rate above a proposed lower bound. A sufficiently long but finite protocol on $`l`$ copies returns $`s`$ Bell pairs at rate $`s/l`$ above that bound with arbitrarily small joint infidelity. The same protocol keeps infidelity at most $`\epsilon`$ in a neighborhood of the input by continuity of this finite output, starting with error below $`\epsilon/2`$.

Repeat that fixed protocol independently. After bilateral Pauli twirling, the error on each block is a classical distribution on $`4^s`$ Bell labels with total nonidentity mass at most $`\epsilon`$. Its entropy is at most $`h_2(\epsilon)+2s\epsilon`$ for small $`\epsilon`$, where $`h_2`$ is binary entropy. The [hashing bound](../references/RELATED_WORK.md) on these independent blocks yields at least

```math
[s-h_2(\epsilon)-2s\epsilon]/l
```

pairs per input, in the sense of achievable rates below this expression. Hashing applies to the independent **blocks** even when errors inside one block are correlated. The loss can be made smaller than the original margin. This proves the needed lower semicontinuity. At zero rate it follows from nonnegativity.

As $`d`$ tends to infinity, $`mh/d\to1`$ and $`y'\to y`$. The inequality above gives $`\liminf_d a_d\ge a_m`$ for every fixed $`m`$. Taking the supremum and using the trivial reverse bound for the upper limit proves [Theorem 2](README.md#rate-task).

## What a positive finite rate implies

A positive rate at even one fixed dimension supplies a finite protocol producing a qubit pair with overlap strictly above any specified target below one. If necessary truncate an almost surely terminating local protocol with sufficiently small loss. Its strict margin survives nearby inputs. Collecting a constant number of matches at that dimension from order $`d`$ inputs then suffices. Bob sends their positions using order $`\log d`$ bits and a fixed budget finishes the finite protocol. The two converse bounds still apply.

On the explicit rectangle the qutrit filter, recurrence to overlap above 0.95 and hashing give a positive qutrit rate. For example, operate on independent groups of the fixed budget of qutrits in the [construction](protocol.md#a-fixed-supply-and-a-fixed-feedback-budget), return a product pair on exhaustion, then twirl. The overlap exceeds 0.9, where the Bell error entropy is less than one bit. Thus the high-dimensional rate is of order $`1/d`$ even though no individual input has a successful qubit filter.

The theorem gives a limit rather than its numerical value. Determining whether any finite dimension works for an arbitrary ray includes hard distillability questions on the Werner line $`y=0`$.
