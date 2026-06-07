# Stage 4 — Deep learning

> Now the foundations pay off. Everything here is a recombination of Stages 0–3.

## Core ideas to internalize

- **The multilayer perceptron** and the **universal approximation theorem** —
  what it does and does *not* promise.
- **Backpropagation** as the chain rule applied over a computational graph.
  Implement it once by hand; never forget it.
- **Convolutional networks** — weight sharing and translation equivariance as
  *inductive biases*, the key concept that explains why architecture matters.
- **Sequence models:** RNNs, the vanishing-gradient problem, LSTMs as a
  solution, and why the field largely moved past them.
- **The Transformer and attention** — the architecture behind essentially all
  current frontier models. Understand self-attention as a learned, content-based
  weighting over a set, and why it parallelizes where RNNs don't.
- **Regularization and training in practice:** dropout, batch/layer
  normalization, residual connections — and the inductive-bias reasoning behind
  each.

*Resources:* Goodfellow, Bengio & Courville, *Deep Learning* (free online); the
original *Attention Is All You Need* paper plus a good annotated walkthrough;
Andrej Karpathy's *Neural Networks: Zero to Hero* series (builds a Transformer
from scratch — pairs beautifully with theory-first study).

## Checkpoints

- [ ] You can draw the attention mechanism's computation and explain each matrix
  multiply.
- [ ] You can implement a small MLP and a minimal Transformer block.

## 🔧 Build

Build a multilayer perceptron from scratch with your own backprop (verify it
with the **Stage 0 gradient checker**) and train it on MNIST. Then implement a
single self-attention head and a minimal Transformer block from the equations,
and train a character-level language model on a small text corpus.

**Done when:** your hand-written backprop matches autograd, and your tiny
Transformer generates text that's recognizably learned from the corpus.

---

## Colab workflow — the GPU annex

Stages 0–3 are pure NumPy and run locally. Stage 4 wants a GPU, so it runs in
**Google Colab** — but this repo stays the source of truth.

**Round-trip:**

1. **Open the notebook in Colab.** Upload
   [`stage4_colab.ipynb`](stage4_colab.ipynb), or open it from GitHub once
   you've pushed (`File ▸ Open notebook ▸ GitHub`).
2. **Run the first cell.** It clones the repo (set `REPO_URL` first), `cd`s in,
   `pip install -r requirements-colab.txt`, checks
   `torch.cuda.is_available()`, and adds the repo root to `sys.path` so
   `from shared... import ...` resolves. Switch the runtime to a GPU first:
   *Runtime ▸ Change runtime type ▸ GPU*.
3. **Do the work** — write your MLP/backprop and attention head in the notebook.
4. **Land it back in the repo.** When something works, commit it: the notebook
   itself *and* any logic you extract into `.py` modules (e.g. an `mlp.py` or
   `transformer.py` here in `stage-4-deep-learning/`, or a reusable piece into
   [`../shared/`](../shared/)). The git tree — not the Colab runtime — is the
   record.

**⚠️ Gotcha — Colab runtimes are ephemeral.** When the runtime disconnects or
resets, *everything in it is gone*: files you wrote, installed packages, trained
weights. Nothing persists unless you either **commit it back to this repo** or
save it to **Google Drive** (`drive.mount('/content/drive')`). Treat the Colab
filesystem as scratch space. Re-running the first cell rebuilds the environment
from the repo, which is exactly why the repo must stay the source of truth.

**Extracting modules.** When a notebook cell's logic stabilizes, move it into a
`.py` file and import it back into the notebook. That keeps the algorithm
diffable and testable, lets `from shared... import ...` reuse it, and stops the
notebook from becoming the only copy of your work.
