# A bounded homodyne estimator

Use $`Q=(a+a^\dagger)/\sqrt2`$ and $`P=(a-a^\dagger)/(i\sqrt2)`$ with vacuum variance one half. The source supplies iid copies of an arbitrary one-mode state of mean photon number at most fixed $`E\gt1/2`$. Its parity mean $`p=\mathrm{Tr}(\rho(-1)^{a^\dagger a})`$ has magnitude at least ε. Infer its sign with worst-case error at most 1/3. This is a Wigner sign test at the origin.

A Gaussian encoder applies a displacement and a symplectic matrix S, possibly jointly across copies and any finite number of auxiliary vacua. All output modes suffer independent vacuum attenuation of known fixed transmission $`0\lt\eta\lt1`$. Allow arbitrary joint measurement afterward. The encoder has $`\|S\|^2\le G`$ in Euclidean operator norm, $`G\ge1`$. Random settings and separate fresh blocks with classical feedback are allowed. There is no measurement before attenuation, retained input, or noiseless output path.

**Theorem.** Uniformly in gain as ε tends to zero, the optimal worst-case copy count satisfies

```math
\log N=\Theta_{E,\eta}\left(\log(1/\varepsilon)+\frac{1}{G\varepsilon}\right).
```

Thus a polynomial count is possible exactly when $`1/G=O(\varepsilon\log(1/\varepsilon))`$. The [environment argument](analysis.md) proves necessity.

## A finite operator replaces an infinite inverse

Let $`m=\lceil4E/\varepsilon\rceil`$. Replace parity by its restriction through number m, with zero above. Markov's inequality costs at most ε/4 in expectation. For $`x\ge0`$ define

```math
w_m(x)=e^{-x/2}\sum_{j=0}^{m}(-1)^j L_j(x),\qquad
L_j(x)=\sum_{s=0}^j\binom js\frac{(-x)^s}{s!}.
```

For a uniformly random angle θ let $`Q_\theta=Q\cos\theta+P\sin\theta`$. The phase average of the input characteristic function at $`\sqrt{2x}`$ equals

```math
C(x)=\sum_{k\ge0}\rho_{kk} e^{-x/2}L_k(x).
```

Indeed rotation kills the off-diagonals. Normal ordering the displacement gives the Gaussian factor and equal powers of creation and annihilation on a number state give the polynomial. Each term before multiplying by the state weight is a unitary expectation of magnitude at most one. The integral of $`w_m C`$ on the positive axis equals the truncated parity by Laguerre orthogonality with weight $`e^{-x}`$ (also immediate by Rodrigues' formula and integration by parts). Exchange of sum and integral is dominated by the integrable absolute kernel.

On $`x\ge A=64m`$ each summand of the kernel is bounded by

```math
e^{-x/2}\sum_{s\ge0}\frac{(jx)^s}{(s!)^2}
\le e^{-x/2+2\sqrt{jx}}\le e^{-x/4}.
```

So cutting the integral at A adds at most $`4(m+1)e^{-A/4}\le\varepsilon/4`$ for small ε.

## One shot

Draw x uniformly from zero to A independently of θ. Amplify the selected quadrature by $`\sqrt G`$, contracting its conjugate reciprocally. Divide the noisy homodyne value by $`\sqrt{\eta G}`$ to obtain Y distributed as the input quadrature plus independent Gaussian noise of variance $`v=(1-\eta)/(2\eta G)`$. Return

```math
Z=A w_m(x)e^{vx}\cos(\sqrt{2x}\,Y).
```

Averaging Y cancels the exponential. The score mean is the cut integral. Its absolute value is at most $`B=A(m+1)e^{vA}`$. Hoeffding's inequality with $`\lceil32 B^2\log(6)/\varepsilon^2\rceil`$ copies makes the sample mean accurate to ε/4 except with probability at most 1/3. Taking its sign proves the upper bound. This is a sample result with ideal homodyne, angle control and arithmetic. The pump energy, detector resolution and conditioning of the polynomial evaluation are separate costs.

[What the lost light reveals](analysis.md) · [Sources](../references/README.md) · [Overview](../README.md)
