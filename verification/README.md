# Checking the calculations

Run these commands in a Python 3.12 virtual environment at the repository root.

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

Expected output with NumPy 2.3.5 and Python 3.12.16 follows.

```text
Fourier and padded Hadamard reductions passed
Qutrit filters passed, including point C
Bell-projector sums passed for 1 through 6 receivers
Overlap lower bound after 37 levels: 0.95845721
```

- [The script](check.py) constructs the input from antisymmetric vectors and diagonal weights. It contracts each matched measurement separately, including incomplete groups of labels and padding. It compares the output matrices and total probabilities with the [dimension formulas](../science/protocol.md#reducing-the-dimension).
- Direct products of the two-qutrit maps check the [filter](../science/protocol.md#opposite-parities) without relying on the partial-transpose witness. Independently assembled singlet-projector sums check the [monogamy constant](../science/converse.md#a-bound-with-receiver-flags) by diagonalization. The absolute numerical tolerance is 1e−11.
- The [recurrence](../science/protocol.md#a-fixed-supply-and-a-fixed-feedback-budget) starts at 0.501. Rational arithmetic with downward rounding to ten decimal places preserves a lower bound by monotonicity.

The finite matrices test normalizations and signs. The general budget, flag argument and dimension limit are analytical results. The script never allocates the large supply used in the existence proof.

[Scientific statements](../science/README.md) · [Overview](../README.md)
