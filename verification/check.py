"""Small independent checks of the distillation arguments. Run without optimization."""
from fractions import Fraction as Q
from math import sqrt

import numpy as np


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=1e-11, rtol=0)


def source(d, x, y):
    # Build from weighted pure states, without using the swap matrix.
    out = (1 - x) * np.eye(d*d)
    for i in range(d):
        out[d*i+i, d*i+i] += y*d
        for j in range(i):
            u, v = d*i+j, d*j+i
            out[u, u] += x
            out[v, v] += x
            out[u, v] = out[v, u] = -x
    close(out.trace(), d*((1+y)*d-x))
    return out


def check_masks(d, h, size, walsh):
    x, y = .99, .52
    raw = source(d, x, y)
    yp = y*d/(3*h)
    target = source(3, x, yp)
    chance = 0
    for t in range(size):
        if walsh:
            v = np.array([(-1)**bin(t & c).count("1") for c in range(h)])
        else:
            v = np.exp(2j*np.pi*t*np.arange(h)/h)
        row = np.zeros((3, d), complex)
        for c in range(h):
            row[:, 3*c:3*c+3] = np.eye(3)*v[c]/sqrt(size)
        both = np.kron(row, row)
        pair = both @ raw @ both.conj().T
        close(pair, (h/size)**2 * target)
        chance += pair.trace().real / raw.trace()
    close(chance, h**2/size * target.trace()/raw.trace())


def check_filter(x, y):
    r = source(3, x, y)
    two = np.kron(r, r).reshape((3,)*8)
    two = two.transpose(0, 2, 1, 3, 4, 6, 5, 7).reshape(81, 81)

    def modes(sign):
        k = np.zeros((2, 9))
        for j in (1, 2):
            k[j-1, j] = 1/sqrt(2)
            k[j-1, 3*j] = sign/sqrt(2)
        return k

    act = np.kron(modes(1), modes(-1))
    tau = act @ two @ act.T
    singlet = np.array([0, 1, -1, 0])/sqrt(2)
    weight = singlet @ tau @ singlet
    a = 1-x+3*y
    close(tau.trace(), a*a-x*x+a+2)
    close(2*weight, a*(1+x)+1+x*x)
    if x == 1 and y == .5:
        close(tau.trace()/r.trace()**2, 19/441)
        close(weight/tau.trace(), 10/19)
    return weight/tau.trace()


def check_star(k):
    # Computational-basis sum of pairwise singlet projectors.
    ids = np.arange(2**(k+1))
    result = np.zeros((len(ids), len(ids)))
    for i in range(k):
        a = ids[((ids >> k) != ((ids >> i) & 1))]
        result[a, a] += .5
        result[a, a ^ (1 << k) ^ (1 << i)] -= .5
    close(np.linalg.eigvalsh(result)[-1], (k+1)/2)


def check_recurrence():
    # Avoid growth of rational denominators via monotone rounding down.
    scale = 10**10
    f = Q(501, 1000)
    for _ in range(37):
        u = (1-f)/3
        p = (f+u)**2+4*u*u
        if p < Q(5, 9):
            raise ArithmeticError("recurrence acceptance bound failed")
        f = Q(((f*f+u*u)*scale)//p, scale)
    if f <= Q(95, 100):
        raise ArithmeticError("overlap bound failed")
    return float(f)


if __name__ == "__main__":
    for d in (6, 7, 8, 9, 10, 11, 15, 16, 17):
        h = d//3
        check_masks(d, h, h, False)
        check_masks(d, h, 1 << (h-1).bit_length(), True)
    print("Fourier and padded Hadamard reductions passed")
    for x in (1, .99):
        for y in (.5, .52, .525):
            if check_filter(x, y) <= .501:
                raise ArithmeticError("filter overlap bound failed")
    print("Qutrit filters passed, including point C")
    for k in range(1, 7):
        check_star(k)
    print("Bell-projector sums passed for 1 through 6 receivers")
    print(f"Overlap lower bound after 37 levels: {check_recurrence():.8f}")
