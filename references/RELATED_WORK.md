# Where the ingredients enter

[Overview](../README.md) · [Scientific statements](../science/README.md) · [Bibliography](references.bib)

## The canonical states

[DiVincenzo, Shor, Smolin, Terhal and Thapliyal](https://arxiv.org/abs/quant-ph/9910026) introduced the two-parameter family and the question of distillation from many copies. In their basis of identical-label states, antisymmetric pairs and symmetric pairs of distinct labels, the three respective eigenvalues here are

```math
(a_{\rm D},b_{\rm D},c_{\rm D})
=\frac{1}{Z_d}(1-x+yd,1+x,1-x).
```

[Tabia, Chen and Hsieh, v2](https://arxiv.org/abs/2608.08836v2) establish the one-copy versus two-copy separation at point C and in neighborhoods of it. Their Section III gives witnesses and Appendix B gives the qutrit filter used here. The numbers 19/441 and 10/19 come from that filter. The single-copy criterion and the existence of two-copy success at C are prior results.

Their equation (28) gives a segment certified by a particular two-copy witness from C toward B. Its fractional length tends to zero. The [dimension reduction](../science/protocol.md#reducing-the-dimension) certifies a segment of nonvanishing length at large dimension. Indeed mixing B with weight $`u`$ into C keeps $`x=1`$. Since the coefficients of $`I-S`$ at C and B are $`2/[d(3d-2)]`$ and $`1/[2d(d-1)]`$, respectively, the resulting $`y`$ tends to $`(2+u)/(4-u)`$. For example $`u=1/25`$ gives a limiting $`y=17/33`$, strictly inside the interval in [Theorem 1](../science/README.md#finite-task). This comparison concerns certified regions, leaving the true two-copy boundary open.

## Distillation and its costs

[Bennett, DiVincenzo, Smolin and Wootters](https://arxiv.org/abs/quant-ph/9604024) supply recurrence and hashing. The [Horodecki review](https://arxiv.org/abs/quant-ph/0702225v2) covers partial transpose, qubit distillation and the general hashing inequality. [Vidal and Werner](https://arxiv.org/abs/quant-ph/0102117) bound distillable entanglement with logarithmic negativity. [Schmitt and Sutter](https://arxiv.org/abs/2610.35722) address continuity of distillable entanglement. Our [rate argument](../science/rate.md#removing-the-remainder) needs only a one-sided bound at a fixed finite dimension.

[Christandl, Schuch and Winter](https://arxiv.org/abs/0910.4151) study the normalized antisymmetric projector, including small asymptotic yields. That state alone admits single-copy filtering. Adding the unmarked diagonal component here can eliminate every such filter. Pooling matched outputs restores a positive yield at the order allowed by negativity.

## Counting reverse bits

[Ambainis and Yang](https://arxiv.org/abs/quant-ph/0207090) study communication in purification under other input promises. [Kay, Kaszlikowski and Ramanathan](https://arxiv.org/abs/0901.3626) relate cloning and singlet monogamy. [Ahmed and Smith](https://arxiv.org/abs/2607.08591) study probabilistic extraction from subsets of receivers and channel simulation.

The [SWAP measurement converse](https://github.com/GoGoKo699/SWAP-Measurement-Feedback/blob/28ad54f126bc6a1ffac96c2b8a425bcf3931bc6f/science/converse.md) fixes Bob's reply string to analyze an interactive measurement. The [shareable preparation model](https://github.com/GoGoKo699/Shareable-Remote-State-Preparation/blob/07cc4c6811fa273d4d66571188976ed6041613d1/science/model.md) allows a receiver extension when preparing classically specified targets. Here the [flag argument](../science/converse.md#one-guessed-transcript) controls the score of a distilled pair even when observing Bob's agreement with a guessed transcript can destroy extendibility.

These comparisons identify ingredients and differences in the tasks. The bounds concern the stated family and communication model.
