# ManifoldAtlas

A personal, **theory-first** machine-learning study environment. The curriculum
lives in [`ml_theory_first_guide.md`](ml_theory_first_guide.md) — six stages
(0–5), each with *core ideas → a checkpoint → a 🔧 Build* that proves you
understood them. This repo is the workshop where those builds get written.

The guiding rule, from the guide: *read until you can state the idea precisely,
then complete the build that proves you understood it.* The friction between "I
followed the derivation" and "my implementation doesn't converge" is where the
learning happens.

## Structure

```
manifold-atlas/
├── ml_theory_first_guide.md     # the curriculum — source of truth
├── PROGRESS.md                  # master checklist + build dependency map
├── shared/                      # cross-stage utilities (importable: from shared.X import ...)
│   └── gradcheck.py             # finite-difference gradient checker (Stage 0 build)
├── manifold_atlas/              # the named package (project metadata)
├── stage-0-foundations/         # linear algebra, probability, calculus  → SVD + gradcheck
├── stage-1-learning-problem/    # risk, bias–variance, regularization    → over/underfitting curves
├── stage-2-optimization/        # GD, SGD, momentum, Adam from scratch
├── stage-3-classical-ml/        # linear/logistic regression, k-means, boosting
├── stage-4-deep-learning/       # MLP + Transformer (runs in Colab, lands here)
└── stage-5-frontier/            # capstone: reproduce a paper
```

Reusable code goes in [`shared/`](shared/) so later builds can stand on earlier
ones — see the build dependency map at the top of [`PROGRESS.md`](PROGRESS.md).

## Running locally (Stages 0–3 are pure NumPy)

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e .                   # installs numpy + matplotlib, and makes
                                   # `from shared.gradcheck import ...` resolve
```

The editable install (`-e`) puts both `shared` and `manifold_atlas` on your path
without copying files, so edits are picked up immediately. Run a stage's script
the obvious way, e.g. `python stage-0-foundations/svd_compress.py`.

> Optional test deps: `pip install -e ".[dev]"` adds `pytest` if you want to test
> the gradient checker.

## Colab — the GPU annex for Stage 4

Stages 0–3 run locally. Stage 4 (MLP + Transformer training) wants a GPU, so it
runs in **Google Colab** — but the work still lands in *this* repo. The notebook
[`stage-4-deep-learning/stage4_colab.ipynb`](stage-4-deep-learning/stage4_colab.ipynb)
has a first cell that clones the repo, installs
[`requirements-colab.txt`](requirements-colab.txt), detects the GPU, and adds the
repo root to `sys.path` so `from shared... import ...` works in Colab too.

The round-trip and its one gotcha (Colab runtimes are ephemeral — commit your
work) are documented in
[`stage-4-deep-learning/README.md`](stage-4-deep-learning/README.md).

## How I work in this repo

This is a *learning* repo, so the default is **not** to hand over solutions:

- On a build, my pair-programmer acts as a **Socratic tutor** — guiding
  questions, pointers to the relevant theory — and *I* write the algorithm.
  Solutions only get written if I explicitly say **"show me"** or **"write it."**
- When I finish a build, it gets reviewed honestly against that stage's *"done
  when"* criterion — what I met, and what I'd have missed.
- When code breaks, we debug by narrowing it down with questions, not by
  handing me the fix (unless I ask).
- Plumbing (project files, data loaders, plotting, the Colab setup cell) is fair
  game to scaffold — the learning is in the algorithms, not the plumbing.

## About the name

An **atlas** is what you use to chart a **manifold** — a collection of local
coordinate charts stitched into a global picture, which is exactly what this
curriculum is: local builds stitched into real understanding. And yes, the
tangent-space wink is intentional: at a point *p* on a manifold *M*, the tangent
space **T_pM** is the *local linear approximation* — which is precisely what a
gradient is, and what every optimizer in Stage 2 walks along.
