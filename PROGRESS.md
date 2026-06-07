# ManifoldAtlas — Progress Tracker

Every core idea, checkpoint, and build from
[`ml_theory_first_guide.md`](ml_theory_first_guide.md), as a checklist. Tick
boxes as you go. Each build's *Done when* line is the bar to clear.

## Build dependency map

Reusable code lives in [`shared/`](shared/) so later builds stand on earlier
ones:

```
 Stage 0  gradient checker  ──────────────▶  verifies Stage 4 backprop
 Stage 0  SVD               ──────────────▶  returns as Stage 3 PCA
 Stage 2  optimizers (GD/SGD/momentum/Adam) ─▶ power Stage 3 models + Stage 4 training
 Stage 3  linear/logistic regression (from scratch) ─▶ the atoms of the Stage 4 MLP
 Stages 0–4  everything     ──────────────▶  Stage 5 capstone reproduction
```

---

## Stage 0 — Mathematical foundations

**Core ideas**
- [ ] Linear algebra: a matrix is a linear map; vector spaces, rank, the four fundamental subspaces, eigendecomposition, and especially the **SVD** (the single most reused idea in ML).
- [ ] Probability & statistics: random variables, expectation & variance, the major distributions (Gaussian, Bernoulli, categorical, exponential family), conditional probability, Bayes' theorem, and **MLE** (the bridge from probabilistic model to loss function).
- [ ] Multivariate calculus: gradients, the chain rule, Jacobians, and Hessians.

**Checkpoints**
- [ ] Explain why the eigenvectors of a covariance matrix are the principal components.
- [ ] Derive the squared-error loss as the MLE of a model with Gaussian noise.
- [ ] Hand-derive the gradient of a two-layer network's loss with respect to its weights.

**🔧 Build**
- [ ] SVD-based image compression in NumPy: load an image, decompose it, reconstruct keeping only the top-*k* singular values; watch quality degrade as *k* shrinks.
- [ ] A tiny finite-difference gradient checker ([`shared/gradcheck.py`](shared/gradcheck.py)); use it to verify a hand-derived gradient.
- **Done when:** you can show the compression ratio vs. visual quality trade-off, **and** your numerical gradient matches your analytical one to within tolerance.

---

## Stage 1 — The learning problem itself

**Core ideas**
- [ ] Supervised learning as function approximation under an unknown data distribution: minimizing *expected* risk with access only to *empirical* risk on a finite sample.
- [ ] The bias–variance decomposition — as an actual decomposition of expected error you can write down, not a slogan.
- [ ] Generalization & overfitting framed properly: why minimizing training error isn't the goal, and how capacity controls the train/test gap.
- [ ] Regularization as a constraint on hypothesis-space complexity (L2/L1, early stopping — and why they work).
- [ ] A first taste of statistical learning theory: VC dimension and generalization bounds that depend on capacity and sample size.

**Checkpoint**
- [ ] Explain, with a concrete example, why a model with lower training error can have higher test error.

**🔧 Build**
- [ ] Generate synthetic data from a known function plus noise; fit polynomials of increasing degree.
- [ ] Plot training error and held-out test error against model degree on the same axes; watch them diverge.
- [ ] Add an L2 penalty and trace how increasing it moves the curves.
- **Done when:** you've produced the classic U-shaped test-error curve yourself and can point to the exact degree where overfitting begins for your data.

---

## Stage 2 — Optimization

**Core ideas**
- [ ] Convex vs. non-convex objectives, and why the distinction governs what guarantees you get.
- [ ] Gradient descent and its convergence behavior; the role of the learning rate.
- [ ] Stochastic gradient descent — why noisy mini-batch gradients have genuine generalization benefits, not just computational ones.
- [ ] The modern optimizer family: **momentum, RMSProp, Adam** — what problem each one solves.
- [ ] Practical pathologies: vanishing/exploding gradients, ill-conditioning, and saddle points (the real obstacle in high dimensions, not local minima).

**Checkpoint**
- [ ] Explain why SGD with a well-tuned schedule often generalizes better than full-batch gradient descent.

**🔧 Build**
- [ ] Implement plain GD, SGD, momentum, and Adam from scratch — no optimizer library.
- [ ] Run all four on the same loss surface (start with 2D Rosenbrock, then a small regression problem).
- [ ] Plot their trajectories and loss-vs-step curves on shared axes.
- **Done when:** you can see momentum overshoot, watch Adam adapt its step size, and explain from your own plots why each optimizer behaves the way it does.

---

## Stage 3 — Classical machine learning

**Core ideas**
- [ ] Linear and logistic regression — derived from the MLE perspective (the atoms a neural network stacks and bends).
- [ ] Regularized linear models (ridge, lasso) and what the geometry of the penalty does to solutions.
- [ ] Support vector machines and the **kernel trick** — implicit high-dimensional feature maps without ever computing them.
- [ ] Decision trees and ensembles — random forests and **gradient boosting**; *why* boosting works (sequential error correction).
- [ ] Unsupervised methods: k-means, Gaussian mixture models (and the EM algorithm behind them), PCA (back to the SVD).

**Checkpoints**
- [ ] Explain the kernel trick to someone, and why it makes nonlinear classification tractable.
- [ ] Implement linear regression and logistic regression from scratch in NumPy.

**🔧 Build**
- [ ] Linear and logistic regression from scratch — closed-form **and** via your Stage 2 gradient descent (they should agree).
- [ ] k-means; watch it converge on clustered 2D data.
- [ ] Take one real tabular dataset and beat your own logistic regression with gradient boosting (a library is allowed here); explain the gap.
- **Done when:** your from-scratch models match a reference implementation's coefficients, and you can articulate why the boosted model won.

---

## Stage 4 — Deep learning

**Core ideas**
- [ ] The multilayer perceptron and the **universal approximation theorem** — what it does and does *not* promise.
- [ ] **Backpropagation** as the chain rule over a computational graph — implement it once by hand.
- [ ] Convolutional networks — weight sharing and translation equivariance as *inductive biases*.
- [ ] Sequence models: RNNs, the vanishing-gradient problem, LSTMs as a fix, and why the field largely moved past them.
- [ ] The **Transformer and attention** — self-attention as a learned, content-based weighting over a set, and why it parallelizes where RNNs don't.
- [ ] Regularization & training in practice: dropout, batch/layer normalization, residual connections — and the inductive-bias reasoning behind each.

**Checkpoints**
- [ ] Draw the attention mechanism's computation and explain each matrix multiply.
- [ ] Implement a small MLP and a minimal Transformer block.

**🔧 Build**
- [ ] An MLP from scratch with your own backprop (verify it with the Stage 0 gradient checker); train it on MNIST.
- [ ] A single self-attention head and a minimal Transformer block from the equations; train a character-level language model on a small text corpus.
- **Done when:** your hand-written backprop matches autograd, and your tiny Transformer generates text that's recognizably learned from the corpus.

---

## Stage 5 — The research frontier

**Areas to explore** (roughly in order of prior scaffolding needed)
- [ ] Large language models: pretraining objectives, scaling laws, fine-tuning, RLHF and its successors.
- [ ] Generative models: VAEs (the Stage 1 probabilistic framing returns), GANs, and diffusion models.
- [ ] Reinforcement learning: Markov decision processes, value/policy methods, policy gradients.
- [ ] Graph neural networks and geometric deep learning — the inductive-bias lens generalized to non-grid data.

**🔧 Build (capstone)**
- [ ] Pick one paper in your target subfield and reproduce its core result from scratch — implement the method, run it, compare your numbers against the paper's.
- [ ] Write a short report on where you matched, where you didn't, and why.
- **Done when:** you have a working reproduction and an honest write-up of the gaps. This single artifact is the strongest portfolio piece this whole path produces.
