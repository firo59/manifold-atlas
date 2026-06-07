# Stage 2 — Optimization

> Every model in the field is "a loss function plus a way to minimize it."
> Optimization is that second half, and understanding it deeply pays off in
> every subsequent stage.

## Core ideas to internalize

- **Convex vs. non-convex** objectives and why the distinction governs what
  guarantees you get.
- **Gradient descent** and its convergence behavior; the role of the learning
  rate.
- **Stochastic gradient descent** — why noisy gradients from mini-batches are
  not just a computational convenience but have genuine generalization benefits.
- The modern optimizer family: **momentum, RMSProp, Adam** — what problem each
  one solves.
- Practical pathologies: vanishing/exploding gradients, ill-conditioning, and
  saddle points (which, not local minima, are the real obstacle in high
  dimensions).

*Resources:* Boyd & Vandenberghe, *Convex Optimization* (read selectively); the
optimization chapter of Goodfellow's *Deep Learning*.

## Checkpoint

- [ ] You can explain why SGD with a well-tuned schedule often generalizes
  better than full-batch gradient descent.

## 🔧 Build

Implement plain gradient descent, SGD, momentum, and Adam from scratch — no
optimizer library — and run all four on the same loss surface (start with a 2D
function like Rosenbrock, then a small regression problem). Plot their
trajectories and loss-vs-step curves on shared axes.

> These optimizers are **reused**: Stage 3 trains linear/logistic regression
> with your gradient descent, and Stage 4 trains the MLP with it. Consider
> putting them somewhere importable (e.g. promote to [`../shared/`](../shared/))
> once they're solid.

**Done when:** you can see momentum overshoot, watch Adam adapt its step size,
and explain from your own plots why each optimizer behaves the way it does.
