# What the lost light reveals

Choose $`u=(E-1/2)/2`$ and positive real $`a_0=\sqrt{u/\varepsilon}`$. The normalized even and odd superpositions of coherent states at $`\pm a_0`$ have parities ±1 and photon means $`a_0^2\tanh(a_0^2)`$ and $`a_0^2\coth(a_0^2)`$ respectively by their even and odd Poisson expansions. Mix either with weight ε into the common equal mixture of vacuum and one photon. The resulting means are below E for small ε. Their parity means are exactly ±ε.

## Isolate one input inside a joint encoder

Hold every other input fixed and purify those inputs. Consider the global pure outputs of the encoder and beam splitters for the two coherent branches on this input. The trace norm of their outer product after tracing the lost modes is the **root fidelity** of the lost-mode states. Indeed trace-norm duality maximizes the matrix element of a unitary on the retained purification, giving Uhlmann's formula. Discarding extra purification registers can only reduce the norm.

Write the lost quadratures, after subtracting known displacements and choosing signs, as

```math
R_{\rm lost}=\sqrt{1-\eta}\, S R_{\rm in}+\sqrt\eta\, R_{\rm vac}.
```

On those modes alone consider measuring the row of $`S^{-1}R_{\rm lost}/\sqrt{1-\eta}`$ corresponding to the original Q. This single real linear combination is a legitimate quadrature observable. All other inputs cancel. A symplectic matrix has reciprocal singular values, so $`\|S^{-1}\|^2\le G`$. The distributions are Gaussian with means $`\pm\sqrt2 a_0`$ and common variance bounded by

```math
s^2=\frac12+\frac{\eta G}{2(1-\eta)}.
```

Measurement increases root fidelity. Their classical overlap is at most $`e^{-a_0^2/s^2}`$ by direct Gaussian integration. Thus the transmitted interference term is exponentially small in $`1/(G\varepsilon)`$.

## From interference to trials

The cat density matrices have diagonal coherent terms with denominators $`2(1\pm e^{-2a_0^2})`$ and opposite signed cross terms with the same denominators. In their difference the diagonal coefficients are exponentially small and the off-diagonal terms obey the preceding bound. Restoring the mixture weight, changing one slot costs at most $`C\varepsilon e^{-c/(G\varepsilon)}`$ in trace norm for positive constants depending only on E and η.

Telescope over N slots, comparing product sources that differ at one slot per step. Within a block the same encoder acts in each comparison. For feedback, before the changed block the histories agree in law, and all subsequent operations with identical remaining inputs contract trace distance. Conditioning on classically chosen settings preserves the bound, including with retained receiver memory. The final trace norm must reach at least 2/3 to meet both error requirements. This proves the logarithmic order. A bypass would invalidate the inversion on the lost ports and could carry the original state directly.

[Main theorem](results.md) · [Sources](../references/README.md) · [Overview](../README.md)
