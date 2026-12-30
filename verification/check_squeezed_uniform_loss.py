"""Check the averaged-loss inverse on two parity pairs. Python 3, standard library."""
from math import comb, exp, factorial, fsum, pi, sqrt


def simpson(f, lo, hi, n):
    dx = (hi-lo)/n
    return dx/3*(f(lo)+f(hi)+fsum((4 if j % 2 else 2)*f(lo+j*dx)
                                 for j in range(1, n)))


def characteristic(weights, s):
    l, old, total = 1., 0., 0.
    for n, d in enumerate(weights):
        total += d*l
        l, old = ((2*n+1-s)*l-n*old)/(n+1), l
    return exp(-s/2)*total


def check(weights):
    # Signed component difference divided by the common small mixture weight.
    assert abs(sum(weights)) < 1e-12
    assert abs(sum((-1)**n*d for n, d in enumerate(weights))-2) < 1e-12
    g = 4.
    slope = 1/(3*g)
    rate = (1/g+g*slope**2)/(1+slope**2)

    def output(s):
        return simpson(lambda t: exp(-rate*s*(1-t)/2)
                       * characteristic(weights, t*s), 0, 1, 256)

    def window(s):
        return (1-((s-7)/4)**2)**4

    def inverse(s):
        z = (s-7)/4
        derivative = -2*z*(1-z*z)**3
        return s*(rate*window(s)/2-derivative)*output(s)

    target = simpson(lambda s: window(s)*characteristic(weights, s), 3, 11, 256)
    got = simpson(inverse, 3, 11, 256)
    assert abs(target-got) < 1e-7 and target > .01
    print("input integral and reconstruction", target, got)


if __name__ == '__main__':
    m = 3
    check([sum(2*(-1)**n*comb(r, n)/2**r for r in range(m, 2*m+1))/(m+1)
           for n in range(2*m+1)])
    check([exp(-m)*m**n/factorial(n)*2*(-1)**n/(1+(-1)**n*exp(-2*m))
           for n in range(32)])
    # Orthogonal Hermite expansion of the ideal quadrature likelihood difference.
    for m in (16, 32, 64, 128):
        v = 4*sum(comb(2*r, r)/4**r for r in range(m, 2*m+1))/(m+1)**2
        assert 1 < v*m**1.5 < 3
        print("m and scaled squared density norm", m, v*m**1.5)
