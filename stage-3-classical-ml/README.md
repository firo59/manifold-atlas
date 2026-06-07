# Stage 3 — Classical machine learning

> Resist the urge to jump straight to deep learning. The classical models teach
> you the core patterns — and they still win on tabular data, which is most
> real-world data.

## Core ideas to internalize

- **Linear and logistic regression** — derive both from the MLE perspective.
  These are the atoms; a neural network is largely these stacked and bent.
- **Regularized linear models** (ridge, lasso) and what the geometry of the
  penalty does to solutions.
- **Support vector machines** and the **kernel trick** — one of the most elegant
  ideas in ML: implicit high-dimensional feature maps without ever computing
  them.
- **Decision trees and ensembles** — random forests and **gradient boosting**.
  Understand *why* boosting works (sequential error correction) — it's still the
  dominant approach for tabular problems.
- **Unsupervised methods:** k-means, Gaussian mixture models (and the EM
  algorithm behind them), PCA (back to that SVD).

*Resources:* Bishop, *Pattern Recognition and Machine Learning* — the canonical
theory-first text; *ESL* again for statistical depth.

## Checkpoints

- [ ] You can explain the kernel trick to someone and why it makes nonlinear
  classification tractable.
- [ ] You can implement linear regression and logistic regression from scratch
  in NumPy.

## 🔧 Build

Implement linear and logistic regression from scratch (closed-form *and* via
your Stage 2 gradient descent — they should agree). Then implement k-means and
watch it converge on clustered 2D data. Finally, take one real tabular dataset
and beat your own logistic regression with gradient boosting (here you may use a
library), and explain the gap.

> Reuses your **Stage 2 optimizers**. The closed-form and gradient-descent
> solutions agreeing is itself a correctness check.

**Done when:** your from-scratch models match a reference implementation's
coefficients, and you can articulate why the boosted model won.
