# Reading Gaussian gain for parity readout

Start with [Weedbrook et al., *Gaussian Quantum Information* (arXiv v1, 2011)](https://arxiv.org/abs/1110.3234v1). Use sections II.A–C and II.E.1 for phase space, squeezing and homodyne. Rescale the review's unit vacuum variance to one half here. For G = 4 and η = 1/2 the rescaled added variance is 1/8. This reduction feeds the [finite kernel](../science/results.md). Follow the same beam splitter into its other port for the [gain converse](../science/analysis.md).

Each row builds on the previous one. The first 12 steps connect the source to the experiment. The remaining 18 follow the proof from its key observation to the scope of the result.

## Background and preliminaries

| ID | Question | Understanding target |
| --- | --- | --- |
| M01 | What fixes the vacuum scale? | Translate the two quadrature conventions. |
| M02 | Where is parity stored? | Assign alternating signs to number outcomes. |
| M03 | What is promised? | Distinguish a sign margin from a photon cutoff. |
| M04 | How large can a tail be? | Use the first moment to charge rare occupations. |
| M05 | What does phase averaging remove? | Eliminate off-diagonal number terms. |
| M06 | Why a displacement? | Identify the quadrature characteristic function. |
| M07 | What does squeezing stretch? | Pair gain with reciprocal contraction. |
| M08 | What is the other port? | Follow the two beam-splitter outputs. |
| M09 | How is a shot rescaled? | Express homodyne as a noisy input reading. |
| M10 | How can modes mix? | Interpret a symplectic row as a quadrature. |
| M11 | What can the receiver keep? | Trace all paths through the mandatory loss. |
| M12 | Which cost is minimized? | Separate gain and copy count from precision. |

## Narrative and innovation

| ID | Question | Understanding target |
| --- | --- | --- |
| M13 | What is truncated? | Bound the error of a finite parity operator. |
| M14 | Why do Laguerre terms appear? | Count balanced ladder operators. |
| M15 | What isolates one occupation? | Apply weighted orthogonality. |
| M16 | What permits infinite support? | Use bounded characteristic functions. |
| M17 | Why stop at 64m? | Compare polynomial growth with Gaussian decay. |
| M18 | How does a random radius help? | Convert the integral to a score. |
| M19 | What cancels the white noise? | Recover the missing Fourier factor. |
| M20 | How large can a shot be? | Turn the score envelope into sample cost. |
| M21 | Which states hide the sign? | Contrast even and odd interference. |
| M22 | How can a bright cat fit? | Pay energy only on rare draws. |
| M23 | Why purify other inputs? | Expose the trace norm of a cross term. |
| M24 | Where can the environment look? | Undo the interferometer on lost modes. |
| M25 | What limits the added noise? | Use reciprocal singular values. |
| M26 | What destroys coherence? | Compare two displaced Gaussian densities. |
| M27 | Why keep normalization? | Track the residual diagonal difference. |
| M28 | How are copies compared? | Change one input inside the network. |
| M29 | What would a bypass do? | Locate the failed row inversion. |
| M30 | When is testing polynomial? | Combine the opposing gain inequalities. |

[Theorem](../science/results.md) · [What the lost light reveals](../science/analysis.md) · [Reproduction](../README.md)

## Reading parity under hidden uniform loss

Use [Weedbrook et al., *Gaussian Quantum Information*](https://arxiv.org/abs/1110.3234v1), §§II.A–C, II.E and V.B alongside the existing milestones. Rotate the squeeze axis and the readout together. Why does averaging this setting remove number coherences while preserving parity? Check the gain cap at the largest radial scale.

[Work through the argument](../science/squeezed-uniform-loss.md).
