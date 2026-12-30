# Reading parity with a squeezer under hidden uniform loss

Each independent signal has the same unknown state, mean photon number at most one and absolute parity at least ε. A single zero-displacement squeezer of intensity gain at most 1/ε precedes vacuum loss with a fresh hidden transmission uniform on [0,1]. No pilot or auxiliary mode is sent. Allow arbitrary measurements on the outputs.

**Yes.** One can decide the sign with error at most 1/3 using O(ε⁻² log²(1/ε)) copies. The receiver measures a bounded, generally non-Gaussian observable on each output. In contrast, even randomized one-quadrature homodyne with classical adaptation requires Ω(ε^(−7/2)) copies. An unrestricted lower bound is Ω(ε⁻²), already for nearby mixtures of vacuum and one photon by classical binary testing. The logarithmic gap is open. These bounds count samples and gain, with no implementation efficiency claim.

The [gain model](https://github.com/GoGoKo699/Gaussian-Gain-Parity-Readout/blob/613ccebb8d595d6d32e794a81073bbad991375ab/science/results.md) supplies oriented squeezing and radial characteristic functions. The [uniform-loss model](https://github.com/GoGoKo699/Quantum-Pilot-Wigner-Readout/blob/1cfe250e996376eda772a4d54319a24ec353d4e0/science/estimator.md) suggests inverting the averaged channel. Its no-pilot photon-count cost has order ε⁻³ without pre-encoding. Here the inverse acts on a continuum of Weyl operators. Measuring their integral as one observable is essential to the variance bound.

## Average first, then invert

Take [Q,P] = i with vacuum variance 1/2. Orient the squeeze axes uniformly at random and express the measurement in those same axes. Averaging over the chosen orientation is equivalent to dephasing the input in photon number and using fixed axes. It needs no extra physical rotation. Let pₙ denote the populations. Write

    D(ξ) = exp(i(uQ+vP)),     ξ = (u,v),     S = diag(√G,1/√G)
    s = |Sξ|²/2,              C(s) = Σₙ pₙ exp(−s/2) Lₙ(s),

where Lₙ is the ordinary Laguerre polynomial. This last identity for the input characteristic function follows by normal ordering D. The output characteristic function after averaging transmission is

    Y(ξ) = ∫₀¹ exp(−(1−t)|ξ|²/4) C(ts) dt.

Multiply Y(√z ξ) by z and substitute x = zt. Differentiation of the resulting integral from 0 to z at z = 1 gives

    C(s) = (1 + |ξ|²/4 + ξ·∇/2) Y(ξ).

Only a radial derivative is used, and continuity of C suffices. For a compactly supported, real, even smooth weight W, integrate by parts in two dimensions. The observable

    K = ∫ k(ξ) D(ξ) d²ξ,     k = (|ξ|²/4) W − ξ·∇W/2

has expectation ∫ W(ξ) C(s) d²ξ. The integral defines a bounded self-adjoint operator by absolute integrability and symmetry. Use its spectral measurement. Resolving separate quadratures in place of that measurement need not preserve its second moment.

## Cut off the radial integral

Use dyadic L = 1,2,4,…,M. Take smooth functions ψ_L equal to 1 on [0,1] and zero above 2, with compact extensions to the real line and uniformly bounded derivatives through order three. Details of higher derivatives appear below. Define

    h₁(s) = ψ₁(s),
    h_L(s) = ψ_L(s/L) − ψ_{L/2}(2s/L)     for L ≥ 2.

We will measure the contributions (1/2)∫₀^∞ h_L(s) C(s) ds. Their sum differs from parity by O(1/M). Indeed the integral of exp(−s/2)Lₙ(s) without cutoff is 2(−1)ⁿ by the Laplace transform

    ∫₀^∞ exp(−z s) Lₙ(s) ds = (z−1)ⁿ/z^(n+1)    for Re z > 0,

obtained by summing its polynomial terms. For n ≤ M/64 and s ≥ M the absolute integrand is bounded by exp(−s/2+2√(ns)) ≤ exp(−s/4), using the absolute polynomial series. For larger n the cut integral is uniformly bounded. Insert the Fourier inversion of ψ_M(s/M), whose Fourier L¹ norm is uniformly bounded by the common support and two derivative bounds. The Laplace transform has magnitude at most two on Re z = 1/2. Finally Σ_{n>M/64} pₙ ≤ 64/M. Take M the first dyadic above a sufficiently large constant times 1/ε, making bias at most ε/2.

## Localize the observable in both quadrature representations

For each sufficiently large L choose

    R² = A log L,       G = L/R²,

where A is a sufficiently large fixed constant. For smaller L use G = 1 and R² = L. Throughout G ≥ 1, and the maximum gain is at most 1/ε for sufficiently small ε since M = O(1/ε). Write φ for the angle of Sξ. Choose a nonnegative smooth angular factor ω with mean one over the circle, proportional to f_L(G tan φ), where f_L is even, supported on 1/4 ≤ |x| ≤ 1/2 and has integral one. The proportionality constant has order G by change of variable. Use

    W(ξ) = h_L(s) ω(φ) / (4π).

Since det S = 1, this gives the required radial contribution. For L = 1 simply take ω = 1. For L ≥ 2, G tan φ = v/u. Thus the kernel weight k lives where both |u| and |v| lie between cR and CR for fixed positive constants c,C. In the scaled variables ξ/R the amplitude k/L and its first two derivatives are uniformly bounded. Indeed s/L = ((u/R)² + (v/R)²/G²)/2, the angular normalization is O(G), and G R² = L.

Here are explicit regularity details to control the tails. Put b = ⌈log L⌉ + 6. Start with fixed smooth cutoffs having a little extra margin on the specified plateaus and inside the specified supports. Convolve each with 2b normalized uniform densities on [−a/b,a/b] for a fixed sufficiently small a. For the angular function start with an even bump of integral one. These convolutions preserve the uniform low derivative bounds. For order j ≤ 2b the derivative is bounded by C(Cb)ʲ by differentiating j separate boxes, each with derivative of total variation b/a. The same estimates through b+1 apply to the adjacent scale L/2.

Consequently the pure coordinate derivatives of k(R·)/L through order b are bounded by C(Cb)ʲ for order j. To check composition, on the scaled support the quadratic and ratio arguments have Taylor coefficients bounded by Cʲ for positive order j in either coordinate, since |u/R| is bounded below. For order j ≥ 1 of a composite, the chain rule bounds the contribution with outer derivative of order l by

    Cʲ binom(j−1,l−1) (j!/l!) C(Cb)^l.

Use j!/l! ≤ b^(j−l) and sum. Products preserve the bound by the binomial formula. The radial derivative of the angular factor vanishes and the derivative on h_L uses only one additional cutoff derivative, whose fixed low derivatives also remain bounded. For the extra derivative one can differentiate the initial smooth function once before convolution.

In the Q representation, the integral kernel at x,y is the Fourier integral in u of k(u,y−x) with phase u(x+y)/2. In the P representation the other coordinate plays this role, up to signs. Thus in either representation its absolute value is bounded by

    C L R min(1, (R|x+y|)⁻², (C b/(R|x+y|))^b)

on cR ≤ |x−y| ≤ CR, and it vanishes off that strip. This follows by integration by parts zero, two or b times. Row and column integration and the Schur test give ‖K‖ ≤ CL. If the input coordinate satisfies |y| > C₁R or |y| < c₁R, with C₁ large and c₁ small, then |x+y| ≥ c₂R on the strip. Either restricted operator has norm O(L⁻³) by the last bound, choosing A sufficiently large so the ratio Cb/(c₂R²) is at most exp(−6) at large L. The finitely many low scales can be absorbed into constants.

## Charge the variance to input energy

For input number n and its averaged output, let V_L(n) be the second moment of the spectral outcome. The kernel estimates give *separate* bounds by resolving a vector into two pieces in either representation, squaring the norm and averaging over any state decomposition.

    V_L(n) ≤ C L² Pr(|P_out| ≥ c₁R) + O(L⁻⁶),
    V_L(n) ≤ C L² Pr(|Q_out| ≤ C₁R) + O(L⁻⁶).

No joint quadrature distribution is assumed.

* For n ≤ c₀L with c₀ small, use P. At transmission t the quadrature is the sum of the input scaled by √(t/G) and vacuum scaled by √(1−t). The input moment generating function exp(z²/4)Lₙ(−z²/2) is at most exp(z²/4 + √(2n)|z|) by the series bound. Thus the output has the same bound with √(2n) replaced by √(2n/G) ≤ c₁R/2. Chernoff gives probability at most 2 exp(−c₃R²).
* For n > c₀L use Q. Apart from a vacuum tail O(exp(−c₄R²)), the event requires |Q_in| ≤ 2C₁R/√(tG). In a number state with n ≥ 1, the probability of [−w,w] is at most Cw/√n. For w ≤ √n this follows from the oscillator wave function ψ. The derivative of ψ′²+(2n+1−x²)ψ² equals −2xψ², so the maximum is at zero, where the expression is O(√n) by the Hermite values at zero and the central binomial bound. Divide by 2n+1−x². For larger w use probability at most one. Integrating t^(−1/2) gives an output probability at most CR/√(Gn) plus the vacuum tail.

Enlarge A so the exponential tails contribute O(L⁻⁶) after the prefactor. In total,

    V_L(n) ≤ C L⁻⁶ + C R² L^(3/2) 1{n > c₀L}/√n,

with the second term zero at n = 0. Summing V_L(n)/R² over dyadic L costs at most C(1+n) by the geometric series. Draw one scale per copy with probability R²/H, where H is the sum of R² over scales. Report the spectral outcome multiplied by H/R². Its expectation sums the radial contributions, and its second moment is at most C H Σₙ pₙ(1+n) = O(log² M). Chebyshev's inequality for the sample mean proves the claim.

## Two tests of distinguishability

Consider a common equal mixture of vacuum and one photon, replacing weight ε by either of two opposite-parity components. Set m = ⌊1/(8ε)⌋. Two valid choices are the even and odd conditioned fair binomials averaged over r = m,…,2m, or the even and odd coherent cats at amplitudes ±√m. Their means obey the cap for small ε and their parity expectations are ±ε.

For either pair, use the same random squeeze setting under both hypotheses. After the orientation average the signed population differences divided by ε are respectively

    dₙ = average_r [2(−1)ⁿ binom(r,n) / 2ʳ],
    dₙ = exp(−m) mⁿ/n! × [1{even}/Pr(even) − 1{odd}/Pr(odd)],

with probabilities under Poisson(m). The difference after hidden loss is exactly the integral defining Y above with C(s) replaced by ε exp(−s/2) Σ dₙ Lₙ(s). Consequently the actual measured means differ by at least ε, with second moments O(log² M). By Cauchy–Schwarz on the difference of the square roots of the two outcome densities, their squared Hellinger distance is at least a constant times ε²/log² M. This comparison uses the mixed outputs. Neither pair can force an ε⁻³ lower bound here.

For the first pair even *noiseless* single-quadrature homodyne is insufficient at that rate. The state is diagonal, so any squeeze followed by homodyne and loss is a classical rescaling and Gaussian randomization of the same ideal reading. Relative to the vacuum density exp(−x²)/√π, the signed homodyne density for a fixed r divided by ε is

    2(−1)ʳ H_{2r}(x)/(4ʳ r!),

where H is the physicists' Hermite polynomial. Indeed the signed characteristic function is 2 exp(−u²/4)(u²/4)ʳ/r! by the binomial sum, and one can differentiate the vacuum density 2r times. Each full law dominates a fixed fraction of vacuum. Hermite orthogonality therefore bounds the chi-squared divergence by

    C ε² Σ_{r=m}^{2m} binom(2r,r) 4^(−r) / (m+1)² = O(ε² m^(−3/2)).

The entire adaptive transcript can be generated from independent ideal readings. Tensorization of one plus chi-squared divergence and the total variation testing bound give the homodyne lower bound. The distinction is between measuring a coherent operator integral and choosing individual quadratures at random.

For the optical conventions see [Weedbrook et al., Gaussian Quantum Information](https://arxiv.org/abs/1110.3234v1), §§II.A–C, II.E and V.B, rescaling vacuum variance to 1/2. [Butucea, Guţă and Artiles](https://arxiv.org/abs/math/0504058) study noisy homodyne tomography under smoothness assumptions. Here the source constraint is only its first photon moment.

Run `python3 verification/check_squeezed_uniform_loss.py` from the repository root for the [companion checks](../verification/check_squeezed_uniform_loss.py).

[Overview](../README.md)
