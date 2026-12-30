# Gaussian gain for parity readout

**How much squeezing turns exponentially expensive parity tests into polynomial ones?** At fixed optical transmission strictly between zero and one, the required intensity gain has order 1/(ε log(1/ε)) for a promised parity magnitude ε. Even mixing the entire sample in a Gaussian interferometer before the loss cannot lower this order.

The source has a fixed mean photon cap above one half. For each copy, choose a random quadrature, amplify that quadrature and measure it after the loss. A finite photon-number sum turns the reading into a bounded score. Averaging distinguishes the signs with error at most one third.

Gain measures the largest squared quadrature stretch. Every encoded mode passes through the loss. A protected auxiliary output would change the answer.

## Follow the argument

[Model and theorem](science/results.md) · [What the lost light reveals](science/analysis.md) · [Prior work](references/README.md) · [Source bridge and 30 milestones](learning/README.md) · [Reading map](llms.txt)

## Reproduce the example

Python 3.10+ integrates the degree-three kernel by exact factorial moments. The five test occupations give 1, −1, 1, −1 and 0. Leaving residual Gaussian damping changes the vacuum score.

```sh
python3 verification/check.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
