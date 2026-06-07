# Stage 1 — The learning problem itself

> Before any specific model, understand what "learning" formally means. This is
> the stage most self-taught practitioners skip — and it's what separates
> someone who can call `.fit()` from someone who can diagnose why a model fails.

## Core ideas to internalize

- **Supervised learning as function approximation** under an unknown data
  distribution: the goal is minimizing *expected* risk while having access only
  to *empirical* risk on a finite sample.
- **The bias–variance decomposition** — not as a slogan, but as an actual
  decomposition of expected error you can write down.
- **Generalization and overfitting** framed properly: why minimizing training
  error is not the goal, and how capacity controls the gap between training and
  test error.
- **Regularization** as a constraint on hypothesis-space complexity (L2/L1,
  early stopping, and why they work).
- A first taste of **statistical learning theory**: VC dimension, and the idea
  that generalization bounds depend on model capacity and sample size.

*Resources:* early chapters of *The Elements of Statistical Learning* (Hastie,
Tibshirani, Friedman); *An Introduction to Statistical Learning* for a gentler
on-ramp; *Understanding Machine Learning* (Shalev-Shwartz & Ben-David) for the
proofs.

## Checkpoint

- [ ] You can explain, with a concrete example, why a model with lower training
  error can have higher test error.

## 🔧 Build

Generate synthetic data from a known function plus noise, then fit polynomials
of increasing degree. Plot training error and held-out test error against model
degree on the same axes — and watch the two curves diverge. Add an L2 penalty
and trace how increasing it moves the curves.

**Done when:** you've produced the classic U-shaped test-error curve yourself
and can point to the exact degree where overfitting begins for your data.
