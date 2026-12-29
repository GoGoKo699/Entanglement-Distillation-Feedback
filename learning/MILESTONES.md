# From one pair to the dimension limit

[Worked example and source bridge](README.md) · [Scientific account](../science/README.md)

The first eleven milestones connect local tests to communication and rate. The next nineteen build the conversion and its two independent limits, then ask what survives as the local dimension grows. Section numbers refer to the [Horodecki review, arXiv v2](https://arxiv.org/pdf/quant-ph/0702225v2). Each linked question opens the corresponding project argument.

## Background and preliminaries

### M01 · [What does 90% measure?](../science/README.md#finite-task)

Compare Bell overlap with the best product overlap. Including failures sets the operational target.

Start here · Review §XI.B

### M02 · [Which labels survive a swap?](../science/README.md#one-noisy-pair)

Separate identical labels from symmetric and antisymmetric pairs of distinct labels. These sectors fix the source weights.

Builds on M01 · Review §VI.A

### M03 · [Why hide a preparation label?](../science/README.md#one-noisy-pair)

Normalize the three positive components. A flagged antisymmetric component would give the labs extra information.

Builds on M02 · Review §VI.B.9

### M04 · [Which operations cost feedback?](../science/README.md#finite-task)

Trace one path through an interactive protocol and distinguish public random bits from a reply that selects a branch.

Builds on M01 · Review §XI.B

### M05 · [Where does a negative eigenvalue come from?](../science/README.md#why-one-copy-fails)

Transpose the swap on Bob to obtain an unnormalized entangled projector. Its norm grows with dimension.

Builds on M02 · Review §VI.B.1

### M06 · [Why does a qubit filter test rank two?](../science/README.md#why-one-copy-fails)

Pull a negative output vector back through product Kraus maps and track the complex conjugation.

Builds on M04, M05 · Review §XII.D

### M07 · [Can negativity hide from a single pair of qubits?](../science/README.md#why-one-copy-fails)

Relate trace and diagonal norm of a rank-two matrix to the one-copy threshold.

Builds on M05, M06 · Review §XII.H

### M08 · [What makes Bell labels useful?](../science/protocol.md#a-fixed-supply-and-a-fixed-feedback-budget)

Model one amplitude bit and one phase bit. Their parities give two distinct roles for a bilateral CNOT.

Builds on M01, M04 · Review §XII.B

### M09 · [Why can many weak pairs help?](../science/rate.md#removing-the-remainder)

Separate the increase in conditional overlap from the positive rate supplied by hashing after purification.

Builds on M08 · Review §XII.A, F

### M10 · [What can two receivers share?](../science/converse.md#a-receiver-that-could-be-any-of-many)

Interpret an extension as a common joint state with identical marginals. A perfect Bell pair would exclude another receiver.

Builds on M01, M03 · Review §VI.A

### M11 · [How do the resource questions fit together?](../science/README.md#rate-task)

Explain why successful filtering, a guaranteed supply at fixed fidelity and an asymptotic rate have different quantifiers.

Builds on M04, M07, M09, M10 · Review §XII.D, H

## Narrative and innovation

### M12 · [What does local truncation cost?](../science/protocol.md#reducing-the-dimension)

Split labels into rows and columns and keep track of the leftover labels. Their removal shifts the effective noise.

Builds on M02, M03 · Review §VI.B.11

### M13 · [Why measure a flat basis?](../science/protocol.md#reducing-the-dimension)

Compute the fourth powers of the column amplitudes and explain why the diagonal term shrinks.

Builds on M12 · Review §XI.B

### M14 · [Why compare outcomes?](../science/protocol.md#reducing-the-dimension)

Commute the swap through identical row maps. Only matched outcomes are used in the guarantee.

Builds on M13 · Review §XI.B

### M15 · [How can binary hardware handle the remainder?](../science/protocol.md#local-implementation)

Compare exact Fourier rows with restricted Hadamard rows. Preserve the output state while charging the reduced success.

Builds on M14 · Review §XI.B

### M16 · [Where does the singlet advantage enter?](../science/protocol.md#opposite-parities)

Resolve the two qutrit inputs by the locations of their zeros. Opposite local parity changes a crossed sign.

Builds on M06, M14 · Review §XII.D

### M17 · [How much noise can the filter tolerate?](../science/protocol.md#opposite-parities)

Evaluate the worst corner after dimension reduction. A strict margin allows the floor in the column count.

Builds on M12, M16 · Review §XII.D

### M18 · [Why pool matches before pairing?](../science/protocol.md#a-fixed-supply-and-a-fixed-feedback-budget)

Compare waiting for two independent matches with demanding both successes in a predetermined pair. This changes the copy order.

Builds on M14, M17 · Review §XII.B

### M19 · [How many purification levels suffice?](../science/protocol.md#a-fixed-supply-and-a-fixed-feedback-budget)

Relate the fixed overlap margin to iteration of the bilateral map and bound the number of lower-level calls.

Builds on M08, M17 · Review §XII.B

### M20 · [How can retries have a hard cost cap?](../science/protocol.md#a-fixed-supply-and-a-fixed-feedback-budget)

Truncate the recursive procedure using its expected cost. Account for loss on expensive histories even when they are unusually good.

Builds on M18, M19 · Review §XI.B

### M21 · [What must Bob return?](../science/protocol.md#local-implementation)

Encode selected positions and count each later accept bit. This turns a rare event into a logarithmic address.

Builds on M04, M20 · Review §XI.B

### M22 · [Can more clever filtering save copies?](../science/converse.md#the-cost-in-copies)

Apply trace-norm contraction to the complete protocol and use the tiny negative eigenvalue to bound its output.

Builds on M05, M11 · Review §VI.B.1

### M23 · [Why can copies fail to remove shareability?](../science/converse.md#a-receiver-that-could-be-any-of-many)

Construct the antisymmetric extension and group independent copies by receiver. This preserves the extension order.

Builds on M03, M10 · Review §VI.A

### M24 · [What limits simultaneous Bell overlaps?](../science/converse.md#a-bound-with-receiver-flags)

Contract two Bell isometries in a common qubit. The resulting factor of one half controls the full Gram matrix.

Builds on M10, M23 · Review §VI.A

### M25 · [Can a good branch defeat that bound?](../science/converse.md#a-bound-with-receiver-flags)

Condition on all receiver flags. A single successful receiver may keep a perfect Bell pair, so constrain weighted excess instead.

Builds on M24 · Review §XI.B

### M26 · [How does interaction enter the converse?](../science/converse.md#one-guessed-transcript)

Fix a reverse string, broadcast all forward messages and identify the successful marginal for each receiver.

Builds on M04, M23, M25 · Review §XI.B

### M27 · [Why are both costs necessary?](../science/README.md#finite-task)

Sum branch scores and compare the transcript lower bound with the copy bound and the same protocol.

Builds on M21, M22, M26 · Review §XII.D

### M28 · [What transfers from a finite dimension?](../science/rate.md#keep-the-matches)

Use typical counts of matches to convert a small-dimensional rate into a scaled large-dimensional rate.

Builds on M09, M14, M22 · Review §XII.A

### M29 · [Why is a small shift in noise harmless here?](../science/rate.md#removing-the-remainder)

Repeat a fixed block and hash its Bell errors. Explain why lower semicontinuity is needed only at a fixed dimension.

Builds on M09, M28 · Review §XII.F

### M30 · [When does the yield have inverse-dimension order?](../science/rate.md#what-a-positive-finite-rate-implies)

Combine the supremum law, finite construction and converses. Distinguish the established region from the unresolved classification of rays.

Builds on M27, M28, M29 · Review §XII.H
