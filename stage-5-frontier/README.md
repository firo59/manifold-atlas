# Stage 5 — The research frontier

> Once Stages 0–4 are solid, the current landscape becomes readable rather than
> mystifying.

## Areas to explore

Roughly in order of how much prior scaffolding they need:

- [ ] **Large language models:** pretraining objectives, scaling laws,
  fine-tuning, RLHF and its successors.
- [ ] **Generative models:** VAEs (the probabilistic framing from Stage 1
  returns), GANs, and **diffusion models** — the current state of the art for
  image, and increasingly scientific, generation.
- [ ] **Reinforcement learning:** Markov decision processes, value/policy
  methods, policy gradients. A largely separate branch with its own foundations
  — worth a dedicated push.
- [ ] **Graph neural networks, geometric deep learning** — generalizing the
  inductive-bias lens to non-grid data.

*Resources:* at this stage you transition from textbooks to papers. Read
foundational papers in your target subfield, use the *Papers with Code*
ecosystem, and follow a small set of researchers. For research specifically,
reproducing a paper's core result from scratch is the single most valuable
exercise.

## 🔧 Build (capstone)

Pick one paper in your target subfield and reproduce its core result from
scratch — implement the method, run it, and compare your numbers against the
paper's. Write a short report on where you matched, where you didn't, and why.

**Done when:** you have a working reproduction and an honest write-up of the
gaps. This single artifact is the strongest portfolio piece this whole path
produces.
