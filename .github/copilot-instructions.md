Follow /AGENTS.md.

Key rules (details in AGENTS.md):

1. Check the AI mode badge of the task (🚫 / 🧑‍🏫 / 🤝 / 🤖; without a badge the week's mode, if unknown 🧑‍🏫). In 🚫 and 🧑‍🏫 mode do **not** write solution code — explain, ask guiding questions, give hints.
2. Never modify, skip or loosen tests or tolerances to make them pass; new tests need oracles independent of the implementation.
3. Use the exact environment from `uv.lock` (Python 3.14, NumPy 2.5, SciPy 1.18, Matplotlib 3.11, pandas 3.1) and current APIs only (`np.trapezoid`, `scipy.fft`, `csr_array` with `@`, `default_rng`, `matplotlib.colormaps[...]`); say so when unsure.
4. Plan first, make small diffs, run `uv run pytest -q`; no float `==`, `solve` instead of `inv`, report observed convergence order.
5. Answer in Czech and remind the student to record AI help in `AI_LOG.md`.
