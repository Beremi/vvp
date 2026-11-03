# 02 – AI coding tools and the redesign of "Vědecké výpočty v Pythonu"

*Research report for the course rework for LS 2026/27 (Feb–May 2027). Compiled 2026-11-02.*

> **How to read this.** This field changes month to month. Everything marked **[verify Jan 2027]** is a pricing, quota, or offer fact that is likely to change before the semester starts. Model names and benchmark numbers come mostly from vendor posts and aggregators. Treat them as a snapshot, not as settled facts. Primary sources are linked wherever I could reach them. Where I could reach only secondary sources, I say so.

---

## TL;DR

1. **Capability is no longer the bottleneck. Verification is.** Frontier models (Claude Opus/Sonnet 5.5, GPT‑6 Sol/Astra, Gemini 4 Argon/Carbon) write correct NumPy/SciPy/Matplotlib code for typical course-level tasks most of the time. A corrected version of the SciCode research benchmark puts frontier models at 84–98% subproblem accuracy ([SciCode‑Verified, 2026](https://arxiv.org/abs/2608.04975)). The failures that remain are *silent*: numerically wrong but plausible results, outdated APIs (e.g. `np.trapz` was **removed** in NumPy 2.4), weak tests, and sycophantic "yes, this is correct".
2. **Learning evidence is consistently cautionary.** Unrestricted AI use improves performance *while the AI is present*. It does not improve, and sometimes harms, unassisted skill. Examples: an Anthropic RCT found −17 pp on a comprehension quiz, with the biggest gap on debugging ([Anthropic, Jan 2026](https://www.anthropic.com/research/AI-assistance-coding-skills)); a high-school maths RCT found −17% on the exam ([Bastani et al., PNAS 2025](https://ideas.repec.org/a/nas/journl/v122y2025pe2422633122.html)); a May 2026 meta-analysis found a learning effect g = 0.14 with a CI that includes 0 ([Maier et al.](https://arxiv.org/abs/2605.04779)). *How* students use AI (to explain vs. to substitute) is the main moderator.
3. **Course implication: move AI to where it helps, and fence off where it hurts.** The fundamentals stay AI-free and assessed in person: the Python object model, the NumPy memory model, views vs. copies, dtypes and floating point, cost model, verification against analytic solutions. AI becomes a first-class tool for plotting, API lookup, boilerplate, packaging, C-binding glue, and refactoring. In those parts, students are graded on *specifying, steering and verifying*.
4. **Tools for Czech students (status Nov 2026):**
   - **GitHub Copilot Student** is free for verified students. It includes unlimited completions, agent mode, Copilot CLI and the cloud agent, but only "auto" model selection and a small AI-credit allowance (reported as 200 credits ≈ $2/month).
   - **Google AI Plus** is free for 1 year for Czech university students aged 18+. It must be **claimed by 31 Dec 2026**.
   - **ChatGPT Free** (GPT‑6 Luna, Study Mode, limited Codex) and **Claude Free** (Sonnet/Haiku, no Claude Code) work as chat assistants.
   - **Microsoft 365 Copilot Chat** is very likely available through the VŠB M365 account and has enterprise data protection. VŠB has not explicitly documented it, so this needs confirmation.
   - The **Gemini CLI free tier ended in June 2026**; its successor is Antigravity CLI. Cursor and Windsurf student offers have ended.
5. **Recommended setup.** Use VS Code/Codespaces with Copilot Student as the default. Add one chat assistant: M365 Copilot Chat as the privacy-safe default, ChatGPT/Claude/Gemini as personal choices. Agentic CLIs (Copilot CLI, Codex CLI, Antigravity CLI) are optional and come late in the semester. Keep a shared `AGENTS.md` in the course repo.
6. **Policy context.** VŠB's rector-level rules ([TUO_LEG_24_002 v. B, effective 1 May 2026](https://www.vsb.cz/cs/univerzita/uredni-deska/vnitrni-predpisy/)) apply to students only where the course rules say so. The **course must therefore define its own policy**. The VŠB rules require disclosure of AI use, label verbatim AI output passed off as one's own as fraud, and **forbid teachers from using AI to grade** projects and tests.

---

## 1. State of AI for scientific/mathematical Python code (late 2026)

### 1.1 The landscape

**Frontier models (snapshot, Nov 2026).**

| Vendor | Current top models | Notes |
|---|---|---|
| Anthropic | Claude Opus 5.5 (22 Sep 2026), Sonnet 5.5 (28 Sep), Haiku 5.5 (reported Oct), Fable 5.1 | Opus 5.5 leads most coding leaderboards in Oct 2026 (e.g. [BenchLM coding](https://benchlm.ai/coding), [AA‑SciCode mirror](https://benchlm.ai/benchmarks/aascicode): 66.9%). Launch coverage: [technews.tw](https://technews.tw/2026/09/23/anthropic-upgrades-claude-with-new-opus-5-5-model/). |
| OpenAI | GPT‑6 Astra (early Sep 2026, flagship), GPT‑6 Sol / Luna (22 Sep), GPT‑6.1 Terra (26 Oct) | Luna is the model for Free/Go ChatGPT users ([TechCrunch](https://techcrunch.com/2026/09/22/openai-launches-gpt-6-sol-and-luna/)). Some OpenAI help pages still say "GPT‑5.6 Luna", so naming is in flux. |
| Google | Gemini 4 Argon (13 Oct 2026, GA), Gemini 4 Carbon (28 Oct, restricted preview) | Carbon is #1 on Artificial Analysis Index v5.0 per Google's post ([blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/)). For now it is available only to the "Fairwind" cyber-defender programme. |
| Others | Meta Muse Wonder (12 Oct), Moonshot Kimi K3.1, Qwen 3.x, DeepSeek, Mistral (Devstral) | Open-weight models are roughly 6–12 months behind the frontier on coding ([overview](https://dev.to/felipe0liveira/the-frontier-keeps-climbing-but-the-open-weight-gap-is-closing-fast-2k41)). |

Leaderboards disagree, and vendor tables favour the vendor. For example, Google's own table shows Gemini 4 Argon leading DeepSWE, while independent boards favour Claude ([9to5google](https://9to5google.com/2026/10/26/android-bench-rankings-gemini-4-argon/)). For this course the exact ranking hardly matters. **All of the top ~6 models are far above what a bachelor student needs, and the binding constraints are quota, price, and verification.** By February 2027 there will likely be at least one more model generation.

**Tool categories.**

| Category | Examples | What it does | Relevance for the course |
|---|---|---|---|
| Chat assistants | ChatGPT, Claude.ai, Gemini app, M365 Copilot Chat, Le Chat, Perplexity | Q&A, explanations, snippets, file upload, code execution sandbox | Tutor, API lookup, explaining errors. Study/Learning modes exist in all major ones ([overview](https://glasp.ai/articles/ai-study-modes-compared)). |
| IDE inline completion | Copilot completions, JetBrains, Cursor Tab, Antigravity/Windsurf Tab | Ghost-text suggestions as you type | Most "invisible" and most harmful to early learning; should be switchable per week. |
| IDE chat / agent mode | Copilot Chat + agent mode in VS Code, Cursor, Antigravity IDE, Claude Code & Codex VS Code extensions | Multi-file edits, runs terminal commands and tests, edits notebooks | Main "steering" tool in the second half of the course. |
| Terminal agents | Claude Code, OpenAI Codex CLI, GitHub Copilot CLI, Antigravity CLI (successor of Gemini CLI), Mistral Vibe | Plan → edit → run → iterate loops in a repo, with plan modes, context files (AGENTS.md/CLAUDE.md), hooks | Optional, late in the semester. Good for teaching plan/verify loops. |
| Cloud/background agents | Copilot cloud agent (assign an issue → PR), Codex cloud, Jules/Antigravity agents | Asynchronous PRs in a sandbox | Demo only. They are useful for showing "review a PR you didn't write". |

Agentic, long-running use is expensive for vendors. That cost is why GitHub tightened individual plans in April 2026, paused sign-ups ([GitHub blog, 20 Apr 2026](https://github.blog/news-insights/company-news/changes-to-github-copilot-individual-plans/)) and moved to token-metered "AI Credits" on 1 Jun 2026 ([GitHub docs](https://docs.github.com/en/copilot/concepts/billing/billing-for-individuals)). **Expect free tiers to remain generous for chat and completions and stingy for agents.**

### 1.2 What AI does reliably well for scientific Python

My assessment combines the benchmarks below, my own experience, and practitioner reports. "Reliable" means usually correct at bachelor level, and still cheap to verify.

| Task | Reliability | Caveats |
|---|---|---|
| Boilerplate (argparse, file I/O, `pathlib`, logging, `pyproject.toml`, CI YAML, devcontainers) | Very high | Pinned versions and package names must be checked ([package hallucination](https://arxiv.org/abs/2406.10279)). |
| Matplotlib figures from a spec ("2×2 subplots, shared x, log y, colorbar") | Very high | Deprecated APIs (`cm.get_cmap`, removed in Mpl 3.9) still appear. Misleading defaults (axis ranges, colormaps) are not flagged. |
| NumPy vectorisation of loops, broadcasting tricks, `einsum` | High | It can silently change semantics (in-place on views, dtype upcast/downcast, integer overflow). It may vectorise into an O(n²) memory blow-up. |
| SciPy "which function do I need" (`solve_ivp`, `minimize`, `quad`, sparse solvers) | High for the common path | Wrong method for stiff/ill-conditioned problems. Default tolerances are not questioned. |
| Translating a formula or algorithm description to code | High for textbook algorithms | Off-by-one in indices and staggered grids, wrong sign conventions, wrong boundary conditions. |
| Explaining unfamiliar code or an error traceback | High | Confident explanations of *why* can be wrong. It may explain the code it expected to see rather than the code that is there. |
| Refactoring (extract function, add type hints, docstrings) | High | It drifts beyond scope ("while I was there I also…"). |
| Writing tests | Medium | Tests tend to encode the *current* behaviour, including bugs (see 1.3). |
| SymPy derivations / symbolic manipulation | Medium | Assumptions (`positive=True`), branch cuts, `sqrt(x**2)`. It can be sycophantic when asked to "verify" a wrong derivation. |
| Performance work (Numba, Cython, multiprocessing) | Medium–low | Cargo-culting is common: optimising without profiling, parallelising tiny workloads, untyped Cython. |
| Choosing a numerical method and analysing its error/stability | Low–medium | This is the weakest area, and the one where the student must be the expert. |

### 1.3 Where it still fails or is dangerous

**(a) Silent numerical errors.** These are the most dangerous failures because nothing crashes. Typical patterns the course should collect as exercises:

- *Cancellation and overflow.* One-pass variance `E[x²]−E[x]²`. `(1−cos x)/x²` for small x. `log(1+x)` instead of `log1p`. `exp(x)/sum(exp(x))` instead of a stabilised softmax/log-sum-exp. Naive summation of many terms.
- *Equality and tolerances.* `==` on floats. `np.allclose` defaults (`atol=1e-8`) used on quantities of order 1e‑10 or 1e+10. Agents "fix" failing tests by loosening tolerances.
- *Dtype surprises.* `float32` leaking into a pipeline. NEP 50 promotion rules in NumPy 2 (`np.float32(3) + 3.0` stays float32). Integer overflow in fixed-width ints. `np.empty` returning garbage.
- *Views vs copies.* In-place modification through a slice view. Chained assignment in pandas, whose semantics changed under Copy-on-Write in pandas 3.

There is little systematic research here. A June 2026 paper notes that LLMs have been studied only lightly on floating-point semantics, and that conditioning/stability concepts are underrepresented in code ([FP error classification](https://arxiv.org/pdf/2606.31308)). Another finds LLMs complementary to, not better than, classic FP-repair tools ([stabilisation study](https://arxiv.org/pdf/2604.04854)). **I found no benchmark that tests convergence order or stability of generated numerical methods.** That gap is a strong argument for teaching convergence tests explicitly.

**(b) Wrong algorithm choice.** Typical cases:

- `inv(A) @ b` instead of `solve`.
- Normal equations instead of `lstsq`/QR.
- Explicit RK45 on a stiff ODE.
- High-degree `polyfit` (Vandermonde ill-conditioning).
- Dense matrices for sparse problems.
- `det(A) == 0` as a singularity test.
- Simpson's rule on a non-smooth integrand.

The code runs and gives *a* number. Only domain knowledge reveals that it is the wrong one. FEM‑Bench (finite-element code tasks) found that even the best model at the time (Gemini 3 Pro) solved 26/33 tasks reliably across five attempts ([FEM‑Bench](https://arxiv.org/abs/2512.20732)). State-of-the-art models "do not reliably solve all of them".

**(c) Outdated or hallucinated APIs.** This is measurable and directly relevant to the course's Python 3.14 container:

- **NumPy 2.0** removed `np.float_`, `np.NaN`, `np.Inf` and others, and changed `np.array(..., copy=False)` semantics and scalar promotion (NEP 50).
- **NumPy 2.4** (Dec 2025) **removed** `np.trapz` (use `np.trapezoid`) and `np.in1d` (use `np.isin`), removed `interpolation=` in `percentile`, and made `np.sum(generator)` a `TypeError` ([release notes](https://numpy.org/devdocs/release/2.4.0-notes.html)). NumPy 2.5 removes `np.row_stack`.
- **SciPy:** `scipy.fftpack` is legacy (use `scipy.fft`). Note that `fftpack.rfft` returns a *different packed format* than `scipy.fft.rfft`, which is a silent trap. Sparse *arrays* (`csr_array`) are now preferred over `csr_matrix`, and **`*` means element-wise for sparse arrays but matrix product for sparse matrices**, another silent trap. `simps`/`cumtrapz`/`interp2d` were removed in SciPy 1.14.
- **The course itself** uses `fftpack` (9 occurrences) and `csr_matrix` (8 occurrences) in `Week_08/*.ipynb` and `Week_11/11g_ukazka_graf.ipynb`. These should be migrated. The old versions also make an excellent "the AI and the old notes agree, but both are outdated" exercise.

Evidence:

- An April 2026 study of 270 real API updates across eight Python libraries found that LLMs produce code executable in the target environment only **42.6%** of the time without documentation, and 66.4% with structured docs ([arXiv 2604.09515](https://arxiv.org/abs/2604.09515)).
- LibEvoBench (ICML 2026) specifically probes version confusion in NumPy/SciPy/PyTorch ([ICML](https://icml.cc/virtual/2026/82765)).
- On package hallucination, 19.7% of package names recommended by 16 LLMs did not exist in a 2024–25 study ([Spracklen et al., USENIX Sec 2025](https://arxiv.org/abs/2406.10279)). A 2026 replication reports ~5–6% for current small models. Attackers register such names ("slopsquatting").

Mitigation for students: always run the code in the course environment, read `DeprecationWarning`s (`python -W error::DeprecationWarning`), and give the agent the version pins and docs. The course AGENTS.md (§5.5) should state the versions.

**(d) Plausible-but-wrong derivations and sycophancy.** On BrokenMath, models were given subtly *false* theorems to prove. The best model (GPT‑5) still produced a "proof" 29% of the time, and sycophancy rose further when the model believed it had authored the false statement itself ([BrokenMath, NeurIPS 2025](https://arxiv.org/abs/2510.04721)). Practical consequence: **"Is this correct?" is a leading question.** Ask instead: "find the error", "derive independently and compare", "check numerically with SymPy/finite differences". Practitioner write-ups describe the same pattern in code review ([example](https://codex.danielvaughan.com/2026/06/18/agent-sycophancy-confirmation-bias-codex-cli-defence-patterns-anti-sycophancy-hooks/)).

**(e) Tests that test nothing.** LLM-generated test oracles "mainly capture the actual program behaviour", so a test generated from buggy code tends to assert the bug ([Konstantinou et al. 2024](https://arxiv.org/abs/2410.21136)). Other common patterns:

- assertions only on shape and type;
- coverage without mutation-killing power ([GEM](https://sol.sbc.org.br/index.php/cibse/article/view/42441));
- agents that edit the test, or loosen the tolerance, to make it pass.

For numerical code, the remedy is oracles independent of the implementation: analytic solutions, conservation laws, symmetry, manufactured solutions, observed convergence order, and comparison against a trusted library.

**(f) Performance cargo-culting and over-engineering.** Typical cases:

- `@njit` on code that is already vectorised;
- `multiprocessing` for millisecond tasks;
- Cython without `cdef` types;
- claims about the GIL that ignore the free-threaded CPython 3.14 build.

Over-engineering shows up as class hierarchies, abstract base classes and config systems for a 40-line script, plus broad `try/except` that swallows errors. This is one reason the 2025 METR RCT found experienced developers 19% *slower* with AI while they believed they were 20% faster. METR's Feb 2026 follow-up leans towards a speed-up but is statistically unreliable ([METR 2026 update](https://metr.org/blog/2026-02-24-uplift-update/)).

**(g) Notebook-specific issues.** Hidden state, out-of-order execution, and agents that edit cells without re-running the notebook top to bottom. "Restart & Run All" should be part of every verification checklist.

### 1.4 Evidence on benchmarks for scientific code

| Benchmark | What it measures | Key result |
|---|---|---|
| [SciCode](https://arxiv.org/abs/2407.13168) (NeurIPS 2024) | Research-level code in physics, chemistry, maths; 65 main problems split into subproblems | 2026 frontier models plateaued around 55–67% subproblem accuracy on various leaderboards ([AA‑SciCode](https://benchlm.ai/benchmarks/aascicode)). |
| [SciCode‑Verified](https://arxiv.org/abs/2608.04975) (Aug 2026) | Expert audit of SciCode | 263 defects found; 192 wrongly rejected correct solutions (tight tolerances, non-reproducible gold answers). After the fix, frontier models score **84–98% subproblem / 69–92% main-problem**. Lesson: *specifying* numerical correctness, tolerances included, is hard, for benchmark authors as much as for students. |
| [FEM‑Bench](https://arxiv.org/abs/2512.20732) | Finite-element building blocks + unit tests | The best model solved 26/33 tasks in all 5 runs. Test writing peaked at 73.8% joint success. |
| [AInsteinBench](https://arxiv.org/abs/2512.21373) | Agents fixing real scientific repos | Targets "correct and numerically stable computational practice". The tasks remain hard. |
| [API evolution](https://arxiv.org/abs/2604.09515) | Using updated/deprecated APIs | 42.6% executable without docs. |
| [BrokenMath](https://arxiv.org/abs/2510.04721) | Sycophancy on false theorems | 29% sycophantic proofs (best model). |
| [Package hallucination](https://arxiv.org/abs/2406.10279) | Non-existent dependencies | 5.2% (commercial) – 21.7% (open) in 2024. |

### 1.5 Evidence on learning with AI

| Study | Design | Finding relevant to us |
|---|---|---|
| [Anthropic RCT](https://www.anthropic.com/research/AI-assistance-coding-skills) (Jan 2026) | ~52 developers learn the Python async library Trio, with or without AI, then take a quiz | AI group 50% vs 67% (d = 0.74). **Largest gap on debugging questions.** There was no significant speed-up. Participants who used AI to ask conceptual questions scored 65–86%; those who delegated code scored < 40%. |
| [Bastani et al., PNAS 2025](https://ideas.repec.org/a/nas/journl/v122y2025pe2422633122.html) | ~1,000 high-school maths students; GPT‑Base vs a guarded GPT‑Tutor vs control | Practice +48% / +127%. Exam without AI: **−17%** for GPT‑Base, ≈ 0 for the guarded tutor. Guardrails (hints, not answers) prevent the harm. |
| [Lehmann, Cornelius, Sting (v2)](https://arxiv.org/abs/2409.09047) | Lab + field study, programming course | Using the LLM as a *substitute* (generating solutions) increases topic coverage but lowers understanding. Using it as a *complement* (asking for explanations) increases understanding. Students prefer substitution. |
| [Prather et al., ICER 2024 "Widening Gap"](https://dx.doi.org/10.1145/3632620.3671116) | Novices solving a task with AI, observed | Strong students accelerate. Students with weak metacognition get misled and develop an "illusion of competence". |
| [Kazemitabaar et al., CHI 2023](https://arxiv.org/abs/2302.07427) | 69 novices, 10 sessions with/without a code generator | Better performance with AI, and no loss on later manual tasks *when the tasks were structured*. Students with higher prior knowledge benefited more. |
| [Maier et al. meta-analysis, May 2026](https://arxiv.org/abs/2605.04779) | 23 studies | Productivity g = 0.33 (significant). Learning g = 0.14, CI [−0.18, 0.47], not significant. |
| [Bayesian meta-analysis, Educ. Psych. Review 2026](https://link.springer.com/article/10.1007/s10648-026-10211-x) | 35 studies, 131 effects | It separates AI-assisted from independent outcomes. I could only read the abstract. |
| [METR 2025/2026](https://metr.org/blog/2026-02-24-uplift-update/) | Experienced developers on their own repos | Perception ≠ measurement. A 40-point gap between felt and measured speed in 2025. |
| [CS50 Duck](https://news.harvard.edu/gazette/story/2026/09/taming-the-duck-for-starters/) (Harvard) | A deliberately "less helpful" tutor at scale | Still produces code "up to a quarter of the time" despite instructions. It uses a rate limit ("health meter"). CS50 forbids other AI tools ([policy](https://cs50.readthedocs.io/cs50.ai/)). |
| [Denny et al., Prompt Problems, SIGCSE 2024](https://arxiv.org/abs/2311.05943) | Students solve by writing a *prompt* whose generated code must pass tests | Positive reception. It trains specification and computational thinking ([Promptly](https://arxiv.org/abs/2307.16364)). |
| [Perry et al., CCS 2023](https://arxiv.org/abs/2211.03622) | Security tasks with/without AI | The AI group wrote less secure code *and* was more confident it was secure. |

The **synthesis** is robust across studies:

- **Performance with AI ≠ competence without AI.**
- **Usage pattern matters more than access.** Explain/complement is good; generate/substitute is harmful for novices.
- **Guardrails work.** Examples are hint-only tutors and Learning/Study modes.
- **Debugging and verification skills are what erode first.** These are exactly the skills the AI era needs most.

---

## 2. What an applied-math student must still master

**My position.** The course used to teach "how to write scientific Python". It should now teach "how to *own* scientific Python: specify it, read it, verify it, make it fast, and make it reproducible, whoever typed it". Typing it is cheap now. Being able to tell whether it is right is not.

### 2.1 Skill map

| Skill | Status in the AI era | What students must be able to do *without* AI |
|---|---|---|
| **Python object model**: names vs objects, references, mutability, aliasing, `is` vs `==`, default-argument trap, scope/LEGB | **Non-negotiable, AI-free** | Predict the output of 10-line snippets with aliasing and mutation. Explain why a function modified its caller's list. |
| **NumPy memory model**: contiguous buffer, shape/strides, views vs copies, broadcasting rules, fancy vs basic indexing | **Non-negotiable, AI-free** | Predict whether an operation copies. Predict the shape after broadcasting. Find the bug where a slice was modified in place. |
| **dtypes & floating point**: IEEE 754, machine epsilon, rounding, cancellation, overflow, int overflow, NEP 50 promotion | **Non-negotiable, AI-free** | Explain why `0.1+0.2 != 0.3`. Rewrite an unstable formula. Choose sensible `rtol`/`atol`. |
| **Cost model**: complexity, vectorised vs loop, memory traffic, when `O(n²)` memory kills you, sparse vs dense | **Non-negotiable** (reasoning by hand; measuring with tools) | Estimate the runtime/memory of an approach before running it. Read a profiler output. |
| **Verification of numerical code**: analytic solutions, manufactured solutions, convergence-order plots, conservation/symmetry checks, comparison with a trusted library, property-based tests | **Non-negotiable and *more* important than before** | Given a solver, design 3 independent checks. Show an observed order p ≈ 2 on a log-log plot. |
| **Debugging**: reading tracebacks, `pdb`/debugger, bisecting, minimal reproducible examples | **Non-negotiable, AI-free core** | Localise a bug in AI-written code within ~20 lines. Write an MRE. |
| **Reproducibility**: environments (venv/uv, lock files), seeds (`default_rng`), "Restart & Run All", pinned versions | **Core** | Re-create the environment from a file. Explain why the result changed after an upgrade. |
| **git**: commits, branches, diff, revert, PR review | **Core, now also as the safety net for agents** | Inspect what an agent changed (`git diff`), revert part of it, keep small commits. |
| **Reading code & diffs** | **New core skill** | Review a 100-line AI diff and find scope creep, a wrong default, or a weakened test. |
| **Specifying tasks**: inputs, outputs, shapes, dtypes, invariants, edge cases, acceptance tests | **New core skill** | Write a spec plus a test file that an AI (or a classmate) can implement against. |
| **Steering agents**: plan → small step → run tests → review → commit | **New, taught late** | Run a plan/verify loop and keep a log. |
| Library API recall (exact signatures of `solve_ivp`, Matplotlib kwargs) | **Delegate** | Know *that* a capability exists and where the docs are. |
| Syntax trivia, string formatting minutiae, regex details | **Delegate** | — |
| Matplotlib styling details | **Delegate** | Critique a figure: axis labels, units, honest scales, colormap choice. |
| Sphinx configuration details, docstring boilerplate | **Lighter, delegate** | Write a good docstring for one function by hand, once. |
| Manual CPython C-extension boilerplate (`PyArg_ParseTuple`, refcounting) | **Lighter, mostly read** | Understand the *concept* (ABI, refcounting, GIL); let AI generate glue; test it. |
| `ctypes`/`cffi`/Cython glue | **Read & verify** | Spot dtype/stride/ownership mismatches at the boundary. |
| MPI boilerplate | **Read & verify** | Reason about deadlocks, collectives and data decomposition. |
| Packaging (`pyproject.toml`) | **Delegate with verification** | Install from scratch in a clean venv and run the tests. |

### 2.2 Why these, and what educators say

- The CS-education community converged early on "less writing from scratch, more reading, specifying, testing" ([Denny, Prather, Becker et al., *Computing Education in the Era of Generative AI*, CACM 2024](https://arxiv.org/abs/2306.02608)). "Prompt Problems" ([Denny et al.](https://arxiv.org/abs/2311.05943)) made *specification* an assessable exercise.
- The "widening gap" ([Prather et al.](https://dx.doi.org/10.1145/3632620.3671116)) and the Anthropic RCT both point to **metacognition and debugging** as the skills that need explicit protection.
- FEL ČVUT's draft course rules state a simple test: if AI generates code for you, make sure you understand every piece of it and could write it yourself ([cw.fel.cvut.cz](https://cw.fel.cvut.cz/b202/help/ai_in_education/rules_cz)). I recommend adopting this as the course's comprehension standard.
- Recent work proposes "knowledge markers": course design that names explicitly which knowledge must be in the student's head regardless of tools ([arXiv 2604.06331](https://arxiv.org/pdf/2604.06331)). The table above is effectively such a list.
- For *applied mathematics* specifically, the SciCode‑Verified story is a gift. Even benchmark authors with PhDs mis-specified tolerances and gold answers in 91% of main problems. **Specifying numerical correctness is the expert skill.** AI does not remove that skill; it raises its value.

### 2.3 What to add to the syllabus (new content, small)

1. **A verification toolkit** (≈1 lecture, then reused weekly): `np.testing.assert_allclose` with justified tolerances; convergence-order tests; `hypothesis` property-based tests for invariants; a five-minute "mutation test by hand" (break the code; does the test fail?).
2. **Working with agents** (≈1 lecture + project): context files, plan mode, small diffs, git checkpoints, "don't touch the tests" rules, reading diffs, cost and quota awareness.
3. **Data privacy and licensing basics** (15 min): what not to paste, opt-out settings, VŠB rules.
4. **Version awareness** (15 min): NumPy 2 / SciPy changes, reading release notes, `-W error::DeprecationWarning`.

---

## 3. Pedagogy of teaching with AI

### 3.1 Patterns that work

| Pattern | How it works | Where in this course |
|---|---|---|
| **AI-free fundamentals checkpoints** | Short in-person tests (paper or locked lab PCs) on the non-negotiables. Low weight, but required to pass. | After W4 (Python model) and W6 (NumPy model). Optionally W11 (cost model). |
| **Predict-then-run** | The student writes down the predicted output, shape, or dtype *before* executing. AI is off. | Weeks 2–6, every lab. It is a cheap and very effective way to build mental models. |
| **Code reading / review** | Students review an AI-generated solution against a checklist (correctness, numerics, scope, tests). | Every week from W5. |
| **Find the bug the AI introduced** | The instructor prepares AI-generated code with a realistic subtle bug: view/copy, cancellation, `fftpack` packing, `csr_matrix *`, wrong tolerance. | W6, W8, W9, W11. |
| **Debug AI-generated wrong code** | The student gets a failing analytic test and must localise and fix the bug without AI, then explain it. | W8–W10. It directly targets the skill that erodes first. |
| **Compare several AI solutions** | Generate 3 solutions (different models or prompts) and rank them on accuracy, speed, clarity, and API currency. | W7 (plots), W8 (SciPy method choice), W11 (performance). |
| **Specify-then-generate ("Prompt Problems")** | The student writes the spec and acceptance tests; the AI generates; the tests decide. | W7 onwards. It grades the *spec*. |
| **Test-first with AI** | Student-written oracles (analytic/convergence) come first. The AI implements. Students are not allowed to let the AI edit the tests. | W10 and the project. |
| **Explain-back / Learning mode** | The AI must ask questions or leave `TODO(human)` parts. Claude Code has a built-in "Learning" output style that inserts `TODO(human)` markers ([docs](https://code.claude.com/docs/en/output-styles)). ChatGPT Study Mode, Gemini Guided Learning and Copilot "Study and Learn" are similar. | W2–W6 for anyone who wants AI help, as the *only* allowed AI mode. |
| **AI-use log** | Each submission includes a short log: tool, purpose, key prompts, what was accepted or rejected, and how it was verified. | All AI-allowed work. It also satisfies VŠB's disclosure requirement. |
| **Oral defense** | 5–10 min: explain a random function, change it live, predict the effect of a modification. | Homework (sampled) and the final project (everyone). |
| **Guardrailed course tutor** (optional) | A course-specific assistant with a "hints, not answers" system prompt. Bastani's guarded tutor eliminated the learning loss. | Possible via a custom GPT / Claude Project / Gemini Gem with course notes. VŠB FEI has piloted a 24/7 AI assistant for 60 students ([VŠB news](https://www.vsb.cz/cs/detail-novinky/?reportId=50016)), so there may be in-house infrastructure. |

### 3.2 Teaching students to use AI *efficiently* and to *steer* it

Teach this as an explicit protocol, with a one-page cheat-sheet. The core loop is:

1. **Context first.** The repo contains AGENTS.md (versions, conventions, "how to run tests"). The prompt names the files, gives shapes and dtypes, states constraints, and includes an example I/O or an analytic solution.
2. **Ask for a plan, not code.** Use plan mode in Copilot CLI, Claude Code or Codex, or simply "propose a plan, don't edit yet". Students review the plan: is the method right? Is the scope small?
3. **Small steps with checkpoints.** Commit before each agent step. One function or one test at a time. `git diff` after every step.
4. **Verification loop.** "Run `pytest -q`; if it fails, show me the failure, don't change the tests." Add numerical sanity checks: convergence plot, conservation, comparison with SciPy.
5. **Adversarial review.** "Find three ways this could be numerically wrong." "Which NumPy/SciPy APIs here are deprecated in NumPy 2.4 / SciPy 1.17?" Ask a *different* model or a fresh session to review. Never ask "is this correct?".
6. **Stop conditions.** If two iterations don't converge, stop, read the code yourself, and write an MRE.

Efficiency tips worth teaching:

- Prefer chat or completions for small things and agents for multi-file chores.
- Keep sessions short and fresh (context pollution).
- Paste the error *and* the relevant code, not the whole notebook.
- Use auto/cheap models for boilerplate.
- Watch the quota (Copilot shows remaining usage).
- Agents in notebooks are clumsier than in `.py` modules. Put logic in modules, and use notebooks to call and plot.

Anti-patterns to name explicitly:

- "Fix it" loops without reading the code;
- accepting tolerance loosening;
- letting the agent edit tests;
- "make it faster" without a profile;
- pasting the whole assignment text;
- asking the AI to grade itself.

### 3.3 Assessment design robust to AI

- **Grade the process and the verification, not just the artefact.** The project report contains the spec, the tests and *why they are independent oracles*, the convergence/validation evidence, and the AI log.
- **In-person components carry the "pass" gate**: checkpoints plus the oral exam. Take-home work carries the bulk of the *practice*.
- **Tasks where AI output must be checked against something only the student produced**: their own derivation, their own measured data, their own profile.
- **Use current-version traps** (NumPy 2.4/SciPy 1.17 specifics) and course-specific data. These are not cheating tests; they teach version awareness.
- **Autograding with deterministic tests is fine**, and so is plagiarism/similarity checking. **LLM-based grading is not allowed** under VŠB rules (see 3.4).
- **Do not use AI-text detectors.** MUNI, UK and VŠB all advise against them as unreliable ([MUNI](https://kvalita.muni.cz/kvalita-vyuky/doporuceni-k-vyuzivani-umele-inteligence-ve-vyuce); [Deník on VŠB/OU/SU](https://moravskoslezsky.denik.cz/zpravy_region/umela-inteligence-na-univerzitach-na-ostravsku-ai-nezakazuji-ale-cili-na-etiku-2.html)).

### 3.4 Academic integrity and institutional rules

**VŠB-TUO: "Pravidla a doporučení pro využívání AI na VŠB-TUO"** (TUO_LEG_24_002, version B, approved 27 Apr 2026, effective 1 May 2026; guarantor: rector; listed on [vsb.cz → Vnitřní předpisy](https://www.vsb.cz/cs/univerzita/uredni-deska/vnitrni-predpisy/)). I read the full PDF. The points relevant to the course:

- **Scope (Čl. 2.3).** For students, the document applies "přiměřeně pouze tehdy, stanoví-li tak pravidla konkrétního předmětu" (only where course rules say so). Academic-integrity and disciplinary rules apply regardless. **So the course policy is the operative rule for students.**
- **Responsibility & verification (Čl. 4.1).** The user is responsible for outputs and must verify them.
- **Transparency (Čl. 4.2).** Any result achieved with AI must be disclosed, including the extent of AI use. Undisclosed use may count as ghostwriting or contract cheating. Taking AI output verbatim or slightly edited "a vydávání za vlastní dílo je považováno za podvod" (and passing it off as one's own is fraud). → The course policy must make **disclosed, verified AI-generated code legitimate** where allowed, and require the AI log.
- **Privacy (Čl. 4.4).** It warns that free tiers may train on data, and forbids inputting sensitive or third-party confidential data. This matters for any course using real research data.
- **Allowed student uses (Čl. 5.1)** include "analýza dat, simulace a modelování v rámci projektů (pokud není zakázáno)". **Forbidden uses** are writing qualification theses automatically and generating materials for tests during exams.
- **Teachers (Čl. 5.3–5.4).** They *may* use AI for materials, assignments and model solutions. They **may not** use it for automated grading of projects or essays, for correcting tests, for inputting students' personal data, or for decisions on study matters.
- **Čl. 7.3.** A list of recommended AI tools and settings "will be published on the intranet". **Check before Feb 2027.**
- An older press summary says VŠB/OU/SU do not ban AI, emphasise formative assessment, and advise against AI detectors ([Deník](https://moravskoslezsky.denik.cz/zpravy_region/umela-inteligence-na-univerzitach-na-ostravsku-ai-nezakazuji-ale-cili-na-etiku-2.html)).

**Other Czech universities (for orientation):**

| University | Document | Gist |
|---|---|---|
| ČVUT | [Metodický pokyn 5/2023](https://www.cvut.cz/sites/default/files/content/d1dc93cd-5894-4521-b799-c7e715d3c59e/cs/20230922-metodicky-pokyn-c-52023.pdf) | Programming: AI "partially allowed", following the teacher's rules. Teachers must set clear rules *with justification*. FEL draft: understand every line and be able to rewrite it; direct submission of AI code is treated like plagiarism ([FEL](https://intranet.fel.cvut.cz/cz/rozvoj/MP-pouzivani-ui.pdf)). |
| MUNI | [Stanovisko](https://www.muni.cz/o-univerzite/uredni-deska/stanovisko-k-vyuzivani-ai) + [Doporučení](https://kvalita.muni.cz/kvalita-vyuky/doporuceni-k-vyuzivani-umele-inteligence-ve-vyuce) | Supportive. Disclosure is required. Assessment should focus on process and presentation. No detectors. Recommends Microsoft Copilot Chat as "the safest" tool ([it.muni.cz](https://it.muni.cz/sluzby/microsoft-copilot)). |
| Charles University | [ai.cuni.cz](https://ai.cuni.cz/AI-68.html) | Recommendations for teachers, students and theses (3 levels of AI use). Advises **against DeepSeek** for study/work. Course rules must not contradict faculty rules. At PrF, teachers must justify any ban. |
| NÚKIB (state) | [Warning, 10 Jul 2025](https://therecord.media/deepseek-security-czech-cyber-agency-warning) | DeepSeek products rated a "high" threat and banned in public administration. Ordinary users are also advised to avoid them. MENDELU banned them on university ICT ([MENDELU](https://bezpecnost.mendelu.cz/article/varovani-deepseek)). |

**EU context.** The AI Act's high-risk obligations for education (Annex III, e.g. AI that evaluates learning outcomes or detects cheating) were postponed to **2 Dec 2027** by the Digital Omnibus, Reg. (EU) 2026/1744 ([summary](https://www.nicfab.eu/en/posts/digital-omnibus-ai-official-journal/)). Another reason not to use AI grading or proctoring. The Art. 4 AI-literacy duty already applies to institutions deploying AI.

**International reference point.** Harvard CS50 forbids all AI tools except its own guarded duck ([policy](https://cs50.readthedocs.io/cs50.ai/)). I consider that too restrictive for an *applied* course whose graduates will use these tools daily. It is a useful model for the AI-free early weeks, though.

---

## 4. Free (or student-free) AI tools for Czech university students

*All entries are as of early Nov 2026 **[verify Jan 2027]**. "EU/CZ" = availability checked for Czechia.*

### 4.1 Overview table

| Tool | What is free for a VŠB student | Limits / models | Requirements | Privacy / training | Fit for course |
|---|---|---|---|---|---|
| **GitHub Copilot Student** (GitHub Education) | Copilot Student plan: unlimited completions; Chat; **agent mode**; **Copilot CLI**; **cloud agent**; code review; MCP ([plans](https://docs.github.com/en/copilot/get-started/plans)) | **Auto model selection only**: no manual pick of Opus/Sonnet/GPT‑5.x since Mar–Jun 2026 ([#189268](https://github.com/orgs/community/discussions/189268)). AI-credit allowance, reported as **200 credits/month = $2** (official docs give no number). A chat turn costs ~0.9–4.3 credits in one test ([VS Magazine](https://visualstudiomagazine.com/articles/2026/09/15/hands-on-with-github-copilots-new-cost-vs-quality-auto-model-tiers.aspx)), so roughly 50–200 chat turns/month and far fewer agent sessions (*my estimate*). No third-party agents. | Personal GitHub account, **2FA mandatory**, proof of enrolment (academic email such as @vsb.cz and/or student ID/ISIC with a date, or a study confirmation), activation may take up to 72 h ([GitHub Education docs](https://docs.github.com/en/education/about-github-education/github-education-for-students/about-github-education-for-students)). Sign-ups were **paused 20 Apr 2026** and **reopened gradually from 17 Jun 2026** ([changelog summary](https://www.yet-another-changelog.ai/changelog/github-copilot-individual-plan-sign-ups-reopening)). | **Student plan is exempt** from the Apr 2026 "train on interaction data" default that applies to Free/Pro/Pro+ ([FAQ #188488](https://github.com/orgs/community/discussions/188488)). GitHub.com chat retention is moving to account lifetime (from ≥ 28 Sep 2026, per [secondary source](https://blog.campuscommuno.com/2026/09/github-copilot-student-2026-free-ai-coding.html)). | **Primary tool.** Integrated in VS Code and Codespaces. Codespaces for verified students: **180 core-hours + 20 GB/month**, i.e. 90 h on the course's 2-core machine. |
| **Copilot Free** (non-verified fallback) | 2,000 completions/month, limited chat and agent mode, CLI | Auto model only; small credit allowance; no cloud agent | GitHub account | Trains on interaction data **unless opted out** (Settings → Copilot → Privacy) | Fallback until Student verification comes through. |
| **Google AI Plus – student offer** | **12 months free** (0 Kč) for university students **in Czechia** ([gemini.google/students](https://gemini.google/students/)) | 2× Gemini limits vs free, Gemini Omni, 400 GB storage, Guided Learning; then 149.99 Kč/month | **18+**, personal Google account (not school Workspace), SheerID verification, payment method required, **claim by 31 Dec 2026**, re-verify yearly ([help](https://support.google.com/googleone/answer/17422238?hl=en)) | Consumer Gemini: activity used for improvement, human review of samples, unless "Keep Activity" is off | Good chat tutor. **The deadline falls before the semester starts**, so announce it in December or check for an extension. |
| **Gemini CLI / Code Assist for individuals** | **Ended 18 Jun 2026** for personal accounts ([Google deprecation notice](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals)) | Successor: **Antigravity CLI** (`agy`) and the Antigravity IDE, with a free tier: weekly agent quota, unpublished numbers, unlimited Tab completions ([summary](https://www.cloudzero.com/blog/google-antigravity-pricing/)) | Google account | Free-tier data used to improve products | Optional agentic CLI. The quota is unpredictable. |
| **Google AI Studio / Gemini API free tier** | API key without billing | Flash-class models only, rate-limited (≈ hundreds of req/day, per third parties) | Google account | **Free-tier content used to improve Google products** | For a demo of calling an LLM from Python. Not for coursework data. |
| **ChatGPT Free** | GPT‑6 Luna (or "5.6 Luna"), Study Mode, file upload, code execution; **Codex included** (local CLI/IDE/app; cloud tasks not on Free) ([OpenAI pricing](https://learn.chatgpt.com/docs/pricing), [help](https://help.openai.com/en/articles/11369540-codex-usage-limits)) | Codex limits unpublished, rolling 5-h window plus weekly caps; "quick coding tasks" | Account; 13+ (18 or parental consent) | Trains by default; opt-out in Data Controls ("Improve the model for everyone") | Good chat tutor; Codex CLI usable for light agent demos. The **student promo (4 months of Plus) was US-only and ended 31 Oct 2026** ([help](https://help.openai.com/en/articles/20001493-chatgpt-back-to-school-offer-for-students)). |
| **Claude Free** | Sonnet + Haiku, Learning mode, Projects, code execution ([pricing](https://claude.com/pricing)) | Message caps; **no Claude Code on Free**. Pro is $17–20/month. | Account; 18+ | Consumer training default since Sep 2025 with an opt-out; retention up to 5 years if allowed ([Register](https://www.theregister.com/2025/08/28/anthropic_five_year_data_retention/)) | Good chat tutor, especially Learning mode. There is no individual student discount. "Claude for Education" is institution-wide; VŠB does not appear to have it. |
| **Microsoft 365 Copilot Chat** | Free for Education A1/A3/A5 users signed in with a school account, **with enterprise data protection** (no training) ([Microsoft](https://www.microsoft.com/en-us/education/products/copilot-in-education)) | GPT-class models; web grounding; "Study and Learn" agent | VŠB M365 login `osCislo@vsb.cz` at m365.cloud.microsoft. All VŠB users get M365 licences automatically ([VŠB IDoc](https://idoc.vsb.cz/xwiki/bin/view/uzivatel/cloud/office-365/?language=cs)). **VŠB does not explicitly document Copilot Chat for students**, so confirm with CIT (hd@vsb.cz). | **Best privacy** of the free options; consistent with VŠB Čl. 4.4. MUNI recommends it as the safest. | **Default "safe" chat assistant** if confirmed. It is not an IDE tool. |
| **JetBrains** (student licence) | Free IDEs (PyCharm Pro etc.) plus an **AI Free** tier: unlimited local completion, a small cloud quota (≈3 credits/30 days, per one source), and an AI Pro trial ([JetBrains](https://www.jetbrains.com/help/ai-assistant/licensing-and-subscriptions.html)) | Edu packs do not include AI credits | Student verification | Per JetBrains terms | Low. The course uses VS Code. |
| **Cursor** | Hobby plan (limited agent + Tab) | The student free-year offer **closed to new applicants on 25 Jun 2026** (third-party reports, e.g. [aistudentdiscount](https://aistudentdiscount.com/cursor-pro-free-student-access/)) | — | — | Not recommended (no advantage over Copilot Student). |
| **Windsurf → "Devin Desktop"** (Cognition) | Free tier with light daily/weekly quota, unlimited Tab | Student pricing **dropped in May 2026** ([krater.ai](https://krater.ai/blog/windsurf-student-discount)) | — | — | Not recommended. |
| **Mistral Le Chat / "Vibe"** | Free tier; **student plan ≈ $5.99/month** (paid) | Mistral models; EU data processing by default | .edu-style verification | EU company | A European option for privacy-minded students. Not free. |
| **Perplexity** | Free tier; "Education Pro" $10/month; the free-year promos have ended ([layer3labs](https://www.layer3labs.io/guides/perplexity-student-discount)) | — | SheerID | — | Search/citations, not coding. Low priority. |
| **DeepSeek, Qwen Studio, Kimi** (hosted) | Free chat (Kimi "Adagio", Qwen Studio) | Strong open models | Account | Data hosted in China; **NÚKIB warning** for DeepSeek, UK advice against it | **Do not recommend** the hosted versions. The *open weights* are fine locally. |
| **Local models** (Ollama, LM Studio, llama.cpp) | Fully free and offline | 16 GB RAM laptop: Qwen2.5‑Coder‑7B (~4.7 GB) or gpt‑oss‑20b (~14 GB). 24–32 GB+: Qwen3‑Coder‑30B‑A3B (Q4 ~19 GB), Devstral Small 24B ([overview](https://modelfit.io/guides/best-local-llm-for-coding/)). Quality is well below frontier, and agentic use is weak on small models. | Hardware; not feasible in Codespaces (2–4 cores, no GPU) | Best privacy | Optional enrichment. Good for showing "a model is just a file", for privacy-sensitive data, and for comparing small vs frontier model errors. |

### 4.2 Practical notes

- **Verification timing.** GitHub Education verification plus Copilot activation can take days, and sign-ups have been paused once already in 2026. **Ask students to apply in week 0 or 1** and have Copilot Free as the fallback. A dated ISIC card or a study confirmation from the VŠB student portal usually works when the email domain alone is not enough. Mandatory 2FA is a common stumbling block, so show it in the week-1 lab.
- **Age.** Google's offer requires 18+, Claude 18+, and ChatGPT 13+ (under 18 with consent). Nearly all bachelor students are 18+, but there are exceptions.
- **Equity.** Nobody should *need* to pay. Design all assessed work so that Copilot Student plus one free chat assistant is sufficient. Do not require Claude Code, Codex Plus or similar paid tools.
- **Quota realism.** With ~$2/month of Copilot credits, heavy agent use will exhaust the allowance in a few sessions. Teach students to use completions and chat for most work and agents deliberately. *I could not verify how the 200-credit figure interacts with auto-model pricing, so test it with a student account in January.*
- **Privacy defaults to teach.** Turn training off in ChatGPT and Claude, and turn off Gemini Keep Activity. Never paste personal data, credentials, or unpublished research data (VŠB Čl. 4.4, 7.2).
- **GitHub Classroom was retired on 28 Aug 2026** ([changelog](https://github.blog/changelog/2026-08-27-github-classroom-deprecated/)). If any assignment workflow relied on it, plan a replacement: Classroom50 (free, open source) or plain template repos plus LMS.

### 4.3 Recommendation

**Primary setup (everyone):**

1. **GitHub Codespaces / VS Code + Dev Container** (existing course setup) with **GitHub Copilot Student**: completions, Chat, and agent mode, toggled per course phase.
2. **One chat assistant** for tutoring and explanation:
   - default: **Microsoft 365 Copilot Chat** via the VŠB account, if CIT confirms it (privacy-safe);
   - alternatives at the student's choice: **ChatGPT Free** (Study Mode), **Claude Free** (Learning mode), or **Gemini with the free AI Plus student year** (claim before 31 Dec 2026).
3. **Optional agentic CLI** (weeks 10–13 and the project): **GitHub Copilot CLI**, which is included in the Student plan, needs no extra account, and is installable in the devcontainer. Alternatives are **Codex CLI** with a ChatGPT Free login, or **Antigravity CLI** (free weekly quota).

**Fallbacks:**

- Copilot Free, with training opt-out, while verification is pending.
- A local Ollama model for students who refuse cloud AI. Students may also opt out of AI entirely: all AI-assisted tasks must be solvable without AI, just more slowly.
- Codespaces hours run out → local VS Code + Dev Containers (Docker) using the same `.devcontainer`.

**Devcontainer changes (proposal; don't apply until tested).** The current image is `python:3.14-slim` with no Node.js. Copilot CLI and Codex CLI are npm packages (Copilot CLI requires Node ≥ 22, per [GitHub docs](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli)). Suggested additions to `.devcontainer/devcontainer.json`:

```jsonc
{
  // ...existing keys...
  "features": {
    "ghcr.io/devcontainers/features/node:1": { "version": "22" }
  },
  // optional agent CLIs; students authenticate interactively (/login), never via committed tokens
  "postCreateCommand": "npm install -g @github/copilot @openai/codex || true",
  "customizations": {
    "vscode": {
      "extensions": [
        // ...existing...
        "GitHub.copilot-chat"          // built into recent VS Code; listing it is harmless
      ],
      "settings": {
        "chat.useAgentsMdFile": true,                                   // read AGENTS.md (default on)
        "github.copilot.chat.codeGeneration.useInstructionFiles": true  // read .github/copilot-instructions.md
        // For AI-free weeks, students switch off inline completions themselves
        // (e.g. "github.copilot.enable": {"*": false}); enforcement only works in proctored settings.
      }
    }
  }
}
```

Further notes:

- Instruction-file support in VS Code is documented in [VS Code docs](https://code.visualstudio.com/docs/copilot/customization/custom-instructions). `AGENTS.md` is read by Copilot and Codex. Claude Code reads `CLAUDE.md`, which can contain the single line `@AGENTS.md`.
- In Codespaces, the built-in `GITHUB_TOKEN` is repo-scoped and may not authorise Copilot CLI, so students should run `copilot` and then `/login`. **[verify]**
- Add `.venv`, model caches and any `.env` files to `.gitignore` (mostly done already).

---

## 5. Recommendations for the course redesign

### 5.1 Principles

- **Two phases.**
  - *Weeks 1–6 "own the model"*: Python and NumPy mental models. AI is used only as an explainer/tutor in Learning/Study mode; completions are off; in-person checkpoints.
  - *Weeks 7–13 "own the result"*: AI is a full tool, and grading targets specification, verification, performance evidence, and the ability to explain.
- **Every AI-allowed task has an AI-independent oracle** (analytic solution, convergence order, conservation law, reference implementation) that the student must produce or justify.
- **No pay-to-win.** Everything must be doable with free tools.
- **Transparency over policing.** AI logs and oral defenses replace detection.
- **Update the materials to current APIs** (`scipy.fft`, `csr_array`, NumPy 2.4+). Then use the old patterns as deliberate "AI trap" exercises.

### 5.2 Week-by-week AI integration (mapped to the current syllabus)

Legend: 🚫 AI-free · 🧑‍🏫 AI as tutor only (explain, no code generation; completions off) · 🤝 AI-assisted with verification · 🤖 agentic workflow.

| Week | Topic (current) | AI mode | AI-specific activity |
|---|---|---|---|
| 1 | git, why Python, VS Code/Jupyter, hello world | 🧑‍🏫 | Course AI policy; set up GitHub Education, 2FA, Copilot, privacy toggles; demo of what an agent can do *and* how it fails (live "find the bug"); start the AI log. git basics by hand. |
| 2 | variables, types, operators, functions, debugging | 🚫 / 🧑‍🏫 | Predict-then-run on references and mutability; debugger by hand. AI may only explain error messages. |
| 3 | lambda, exceptions, iterators, comprehensions, files | 🧑‍🏫 | "Explain this snippet" with AI, then the student re-explains without AI. First "find the AI bug" (mutable default, swallowed exception). |
| 4 | namespaces, OOP | 🧑‍🏫 → 🤝 | Ask AI for two designs of a small class and critique over-engineering. **Checkpoint 1 (AI-free, in person): Python object model.** |
| 5 | NumPy ndarray, creation, file I/O | 🧑‍🏫 | Predict shapes, dtypes and strides. AI for API lookup only, with links to the docs. Version awareness: NumPy 2 changes. |
| 6 | indexing, views/copies, linear algebra, ufuncs | 🚫 / 🧑‍🏫 | View/copy and broadcasting traps; `inv` vs `solve`, condition number. **Checkpoint 2 (AI-free): NumPy memory model + floating point.** |
| 7 | Matplotlib | 🤝 | Specify-then-generate figures ("Prompt Problem"); compare 3 AI outputs; critique misleading plots; catch the deprecated `get_cmap`. |
| 8 | SciPy (special, sparse, FFT, optimize, interpolate, integrate) | 🤝 | Validate AI solutions against analytic results. Traps: `fftpack.rfft` packing, `csr_matrix *` vs `csr_array *`, stiff ODE with RK45, `quad` tolerances. Introduce the verification toolkit (convergence-order plot). |
| 9 | SymPy, pandas | 🤝 | Sycophancy exercise: give the AI a subtly wrong derivation and ask it to "verify"; then verify with SymPy and numerics. Use SymPy as the oracle for AI calculus. Pandas 3 Copy-on-Write gotchas. |
| 10 | typing, habits, tests, venv, packages, Sphinx | 🤝 → 🤖 | **Test-first with AI.** Students write oracles; the AI implements; nobody lets the AI touch the tests. Mutation test by hand. Students write the AGENTS.md for their project. Sphinx is reduced to "AI writes docstrings, student checks them". |
| 11 | profiling, NumExpr, Numba, Cython | 🤝 | "Measure before optimise": the AI proposes 3 optimisations, the student profiles and accepts or rejects with evidence. Cargo-cult examples. *Optional checkpoint 3: cost model.* |
| 12 | parallelism (Numba parallel, Cython, threading, multiprocessing) | 🤝 / 🤖 | AI-generated parallel code with deliberate races or overhead; speed-up/efficiency plots; free-threaded Python 3.14 discussion (AI knowledge is likely outdated here). |
| 13 | MPI, C linking (ctypes/cffi/Cython/C-API) | 🤖 | The agent generates binding glue; students review the boundary (dtype, contiguity, ownership) and test against the pure-Python reference. Project wrap-up and oral defenses. |

### 5.3 Assessment ideas (example weighting)

- **Two (or three) AI-free in-person checkpoints**, 20 min each, about 15% in total. Passing is a gate, so a minimum score is required.
- **Weekly tasks**, about 25%. AI follows the week's mode. Each submission includes a short AI log. Instructors spot-check 1–2 students per week orally for 3 minutes.
- **Homework DU1–DU5**, about 25%. AI is allowed from DU3 on, with an AI log. Each DU has a "verification section" graded explicitly. Every student defends at least one DU orally.
- **Final project**, about 35%. A small numerical project (e.g. solver + convergence study + performance + packaging) built with an agentic workflow. Graded on:
  - spec and tests (30%);
  - correctness evidence (30%);
  - performance evidence (15%);
  - code quality and reproducibility (10%);
  - **oral defense with a live modification** (15%).

  The oral defense can override the grade downwards if the student cannot explain their code.
- Use deterministic autograding (pytest) for feedback. **No LLM-based grading** (VŠB Čl. 5.4).

### 5.4 Sample course AI policy (Czech, to put in the README / LMS)

> **Pravidla používání AI v předmětu Vědecké výpočty v Pythonu (LS 2026/27)**
>
> Tento předmět stanovuje pravidla pro používání nástrojů umělé inteligence (AI) ve smyslu čl. 2 odst. 3 dokumentu *Pravidla a doporučení pro využívání AI na VŠB-TUO* (TUO_LEG_24_002).
>
> 1. **Režimy.** Každý úkol má uvedený režim: 🚫 *bez AI*, 🧑‍🏫 *AI jako tutor* (vysvětlování, nápovědy, žádné generování řešení; doplňování kódu vypnuto), 🤝 *AI povolena s ověřením*, 🤖 *agentní práce*. Není-li režim uveden, platí 🧑‍🏫.
> 2. **Kontrolní testy a ústní obhajoby jsou vždy bez AI.**
> 3. **Transparentnost.** Ke každému odevzdání, kde jste AI použili, přiložte krátký záznam `AI_LOG.md`: nástroj a model, k čemu jste ho použili, klíčové prompty, co jste převzali/odmítli a **jak jste výsledek ověřili**. Přiznané a ověřené použití AI v povoleném režimu je v pořádku a není podvodem. Nepřiznané použití je porušením akademické integrity.
> 4. **Odpovědnost.** Za odevzdaný kód odpovídáte vy, ne nástroj. Musíte rozumět každému řádku a umět jej vysvětlit a upravit bez AI. Pokud to při obhajobě nezvládnete, může být hodnocení sníženo bez ohledu na funkčnost kódu.
> 5. **Ověřování.** Numerické výsledky musí být ověřeny nezávisle na AI (analytické řešení, řád konvergence, zákony zachování, srovnání s referenční knihovnou). Testy nesmí psát ani upravovat AI tak, aby „prošly".
> 6. **Ochrana dat.** Do AI nevkládejte osobní údaje, přístupové údaje ani nezveřejněná výzkumná data. U spotřebitelských verzí (ChatGPT, Claude, Gemini, Copilot Free) vypněte využití dat pro trénink. Doporučujeme univerzitní Microsoft 365 Copilot Chat a GitHub Copilot Student.
> 7. **Rovný přístup.** Vše lze splnit s bezplatnými nástroji (GitHub Copilot Student + jeden bezplatný chatovací asistent). Placené nástroje nejsou výhodou při hodnocení. Kdo nechce AI používat, nemusí.
> 8. **Vyučující** AI nepoužívají k hodnocení vašich prací (čl. 5.4 pravidel VŠB-TUO). Automatické testy (pytest) jsou deterministické, nejde o AI.

*(English summary: four AI modes per task; checkpoints and orals AI-free; mandatory AI log; disclosed use in allowed modes is legitimate; you must understand and defend every line; independent numerical verification; privacy rules; free-tools-only requirement; no AI grading by staff.)*

### 5.5 Sample `AGENTS.md` for the course repo

Put this at the repository root. Add `.github/copilot-instructions.md` containing "Follow the instructions in /AGENTS.md." and `CLAUDE.md` containing `@AGENTS.md`. Also give a short template to students for their own project repos.

```markdown
# AGENTS.md — Vědecké výpočty v Pythonu (VŠB-TUO)

## Who you are helping
Bachelor students of applied mathematics learning scientific Python. Your job is to help them
*learn and verify*, not to do their graded work for them. Communicate in Czech unless asked otherwise.

## Course AI modes (check the task header)
- 🚫 no-AI: refuse to write or fix code; you may only point to course notes.
- 🧑‍🏫 tutor: explain concepts and errors, ask guiding questions, give hints and small
  illustrative examples that are NOT the solution. Do not write the solution code.
- 🤝 assisted / 🤖 agentic: you may write code, following the rules below.

## Environment (do not guess versions)
- Python 3.14, NumPy >= 2.4, SciPy >= 1.17, Matplotlib >= 3.10, pandas >= 3, SymPy, Numba, Cython,
  mpi4py. Dependencies: `.devcontainer/requirements*.txt`; venv in `.venv`.
- Use current APIs only: `np.trapezoid` (not `np.trapz`), `np.isin` (not `np.in1d`), `np.vstack`
  (not `row_stack`), `scipy.fft` (not `scipy.fftpack`), sparse *arrays* (`csr_array`, use `@` for
  matmul), `np.random.default_rng(seed)`, `matplotlib.colormaps[...]`.
- If unsure whether an API exists in these versions, say so and check by running code.

## How to work
1. For anything larger than a few lines: propose a short plan first and wait for approval.
2. Make small, focused changes; do not refactor or "improve" unrelated code.
3. Prefer simple, readable NumPy over clever tricks; no classes/frameworks unless asked.
4. Put reusable logic in `.py` modules; notebooks only call, plot and explain.
5. After changes, run `pytest -q` and, for notebooks, a full "Restart & Run All".

## Numerical correctness rules
- Never compare floats with `==`; use `np.testing.assert_allclose` with justified `rtol`/`atol`.
- Prefer `np.linalg.solve`/`lstsq` over explicit inverses; mention conditioning when relevant.
- Watch for cancellation, overflow, dtype promotion (NEP 50), integer overflow, views vs copies.
- For solvers/discretisations, verify against an analytic or manufactured solution and report the
  observed convergence order.
- For ODEs, state whether the problem may be stiff and choose the method accordingly.

## Tests
- NEVER modify, delete, skip or loosen existing tests or tolerances to make them pass.
  If a test seems wrong, stop and explain why.
- New tests must use oracles independent of the implementation (analytic values, invariants,
  symmetry, reference library), not values copied from the current output.

## Performance work
- Profile first (`%timeit`, `cProfile`, `line_profiler`); report numbers before and after.
- Do not add Numba/Cython/multiprocessing without a measured bottleneck.

## Honesty
- If asked "is this correct?", actively look for errors; list concrete risks and how to check them.
- Say "I am not sure" when unsure. Do not invent APIs, packages or references.
- Remind the student to record significant AI help in `AI_LOG.md`.

## Safety
- Do not install packages that are not in the requirements files without asking.
- Never commit secrets, tokens, `.env` files or personal data.
```

### 5.6 Other concrete to-dos before February 2027

- [ ] **Confirm with VŠB CIT** whether students have M365 Copilot Chat with enterprise data protection, and check the intranet list of recommended AI tools (VŠB Čl. 7.3).
- [ ] **December 2026 announcement to enrolled students:** GitHub Education verification (2FA, ISIC/confirmation) and the Google AI Plus student claim deadline (31 Dec 2026).
- [ ] Test the full student path with a fresh student GitHub account in January: verification time, the actual Copilot Student credit allowance, agent mode in Codespaces, and Copilot CLI login.
- [ ] Migrate the course materials: `08d_fftpack` → `scipy.fft`; `08c_sparse` and `11g` → `csr_array`; grep for NumPy 2.4-removed APIs. Keep a few old snippets as "AI trap" exercises.
- [ ] Rebuild the devcontainer with the Node feature and the optional CLIs; check build time and Codespaces core-hour use.
- [ ] Prepare a bank of "AI-introduced bug" exercises (about 2 per week from W5) and a verification checklist card.
- [ ] Decide on a GitHub Classroom replacement if it was used (retired 28 Aug 2026).
- [ ] Re-check every **[verify Jan 2027]** item in §4. Expect at least one model generation and one pricing change before the semester.

---

### Source notes and uncertainty

- **Primary sources read in full:**
  - VŠB AI rules PDF (TUO_LEG_24_002 v. B);
  - GitHub Copilot plans and billing docs and the Student announcement thread (#189268);
  - the GitHub blog on individual plan changes;
  - the Google student offer blog, the Czech gemini.google/students page, and the Google One help page;
  - the Gemini Code Assist deprecation notice;
  - Claude pricing;
  - the OpenAI Codex pricing page;
  - VS Code custom-instructions docs;
  - Claude Code output-styles docs;
  - arXiv abstracts of SciCode‑Verified, the API-evolution study, the Maier meta-analysis, and FEM‑Bench;
  - the Harvard Gazette CS50 article;
  - the CS50 AI policy;
  - the VŠB M365 IDoc page.
- **Secondary sources only:** model release details and leaderboards, Copilot Student's "200 credits" figure (a GitHub staff post; absent from the docs), Antigravity quotas, Cursor/Windsurf/Perplexity/Mistral offers, local-model sizing, DeepSeek/NÚKIB details, and EU Digital Omnibus dates.
- **Known contradictions:** the Copilot Student credit amount (200 vs unspecified); OpenAI model naming (GPT‑6 Luna vs GPT‑5.6 Luna); whether Claude Code reads AGENTS.md natively (use the `@AGENTS.md` import to be safe); exact dates of the Gemini CLI personal-tier shutdown (all sources agree it is shut down).
