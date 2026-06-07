# Stage 0 — Mathematical foundations

> You cannot read modern ML papers without these. This stage is non-negotiable.

## Core ideas to internalize

- **Linear algebra.** A matrix is a linear map, and most of ML is what happens
  when you compose, decompose, and invert these maps. Internalize vector spaces,
  rank, the four fundamental subspaces, eigendecomposition, and especially the
  **singular value decomposition** — SVD is the single most reused idea in the
  field (PCA, low-rank approximation, recommender systems, the geometry of
  weight matrices all trace back to it).
- **Probability and statistics.** ML is applied probability. Internalize random
  variables, expectation and variance, the major distributions (Gaussian,
  Bernoulli, categorical, exponential family), conditional probability, Bayes'
  theorem, and **maximum likelihood estimation** — MLE is the bridge between "a
  probabilistic model" and "a loss function you minimize."
- **Multivariate calculus.** Gradients, the chain rule, Jacobians, and Hessians
  — enough to understand backpropagation as repeated application of the chain
  rule, and to read a convergence proof.

*Resources:* Strang, *Introduction to Linear Algebra* (+ MIT 18.06);
3Blue1Brown's *Essence of Linear Algebra* for geometric intuition; Blitzstein &
Hwang, *Introduction to Probability*.

## Checkpoints

- [ ] You can explain why the eigenvectors of a covariance matrix are the
  principal components.
- [ ] You can derive the squared-error loss as the MLE of a model with Gaussian
  noise.
- [ ] You can hand-derive the gradient of a two-layer network's loss with
  respect to its weights.

## 🔧 Build

Implement SVD-based image compression in NumPy — load an image, decompose it,
and reconstruct it keeping only the top-*k* singular values. Watch quality
degrade as you cut *k*. Then write a tiny finite-difference gradient checker and
use it to verify a hand-derived gradient.

> The gradient checker is a **shared** tool — implement it in
> [`../shared/gradcheck.py`](../shared/gradcheck.py) (currently a stub). Stage 4
> reuses it to verify backprop.

**Done when:** you can show the compression ratio vs. visual quality trade-off,
and your numerical gradient matches your analytical one to within tolerance.
