"""Cross-stage utilities reused across the ManifoldAtlas curriculum.

Modules here are imported as ``from shared.<module> import ...`` both locally
(after ``pip install -e .``, or with the repo root on ``sys.path``) and in
Google Colab (where the Stage 4 setup cell appends the repo root to
``sys.path``). Keep things here that more than one stage depends on — e.g. the
Stage 0 gradient checker, which Stage 4 reuses to verify backprop.
"""
