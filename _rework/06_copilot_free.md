# 06 – GitHub Copilot Free as the course's single AI environment

*Researched 2026-11-07. All primary sources were accessed on that date. Course: "Vědecké výpočty v Pythonu", VŠB-TUO, Feb–May 2027, VS Code / Codespaces + Jupyter.*
*Labels: **[doc]** = GitHub or VS Code documentation; **[blog]** = GitHub changelog, blog, or staff post; **[3rd]** = secondary source; **[est]** = my own estimate; **[verify]** = re-check in January 2027.*

---

## TL;DR

- **What Copilot Free gives you, as of 2026-11-07:**
  - 2,000 inline completions/month. Next edit suggestions (NES) appear to count toward this cap.
  - An **unpublished monthly allowance of "GitHub AI Credits"** (1 credit = $0.01) for Chat, agent mode and the CLI.
  - Models via **Auto only**; there is no model picker.
  - Allowances reset on the **1st of each month at 00:00 UTC**.
  - When the credits run out, chat and agent use **stop until the reset**. There is **no fallback model** any more, and Free users **cannot buy extra credits**. Completions keep working while any of the 2,000 remain.
- **What is in Free:**
  - Included: agent mode, Ask/Plan agents, inline chat (including in notebook cells), MCP, custom instructions (`AGENTS.md`, `.github/copilot-instructions.md`, `*.instructions.md`), custom agents, prompt files, and **Copilot CLI**.
  - Not included: cloud agent and Copilot code review. Free gets only "Review selection" in VS Code.
- **Everything is token-billed.** Since 2026-06-01, a "request" is no longer a unit. Each model call (each chat turn and each agent step) costs input + output + cached tokens at the routed model's API price. A cheap Ask turn costs about 0.3–3 credits; a small agent session about 3–30+ credits **[est]**.
- **Student plan** (GitHub Education): same feature set, plus 200 AI credits/month (staff post), unlimited completions, cloud agent, code review, PR summaries, and exemption from training on interaction data. Course line: *"Everything works on Free; Student gives more headroom."*
- **Recommended course AI budget per student:** about **≤ 15 credits/week**. That is about 6–8 Ask turns, or 1 scoped agent session, or a mix. Plan ≤ 4 agent-mode exercises per semester. Calibrate the real Free allowance in January with the method in §4.4.

---

## 1. Copilot Free plan today: limits, counting, models

### 1.1 Limits

| Item | Copilot Free (as of 2026-11-07) | Source |
|---|---|---|
| Price | $0; no card needed; individual accounts without an org/enterprise Copilot seat | [docs plans](https://docs.github.com/en/copilot/get-started/plans) [doc] |
| Inline completions | **2,000 per month.** Per the docs, "inline suggestions" include next edit suggestions, so assume NES share the 2,000 **[verify]** | [docs plans](https://docs.github.com/en/copilot/get-started/plans) [doc] |
| Chat / agent / CLI | "An allowance of GitHub AI Credits". The marketing page says "Limited chat and agent usage". **The amount is not published anywhere official.** | [billing for individuals](https://docs.github.com/copilot/concepts/billing/usage-based-billing-for-individuals) [doc]; [github.com/features/copilot/plans](https://github.com/features/copilot/plans) |
| Flex allotment / extra credits | **Not included.** "Purchase additional GitHub AI Credits: Free – Not included". | [plans page](https://github.com/features/copilot/plans) |
| Reset | Allowance resets "to the full monthly amount at **00:00:00 UTC on the first day of each calendar month**"; no carry-over. In Czech time that is 01:00 CET (Feb–Mar) or 02:00 CEST (Apr–May). | [billing for individuals](https://docs.github.com/copilot/concepts/billing/usage-based-billing-for-individuals) [doc] |
| At the limit | VS Code FAQ: credits and completions are separate pools. "If you've only reached the AI credits limit, you can still use inline suggestions" and vice versa. For Free, the options are to upgrade or "wait until the next month". GitHub's 2026-04-27 post says "Fallback experiences will no longer be available": the old fall-back to a base model when premium requests ran out is gone. | [VS Code FAQ](https://code.visualstudio.com/docs/agents/agent-troubleshooting/faq.md); [GitHub blog 2026-04-27](https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/) |
| Rate limits | Separate, unpublished, temporary ("wait and try again"). | [usage limits](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/usage-limits) [doc] |
| Monitoring | VS Code Status Bar → Copilot icon → **Copilot status dashboard** shows the % of completions used (Free only) and the % of AI credits used. Hovering a chat response shows the credits for that turn. The context-window control shows the session total. | [VS Code optimize usage](https://code.visualstudio.com/docs/agents/guides/optimize-usage.md) |

**About the "50 chat requests" figure.** It came from the December 2024 launch of Free. It still appears on many third-party pages, and some legacy docs pages may repeat it, but it is **obsolete since 2026-06-01**. That day all plans moved to usage-based AI-credit billing ([changelog 2026-06-01](https://github.blog/changelog/2026-06-01-updates-to-github-copilot-billing-and-plans/)). PlanYield (data as of 2026-11-05) also lists the Free allowance as "size not published", with no overage option ([planyield](https://planyield.dev/plans/copilot-free/)) [3rd].

### 1.2 What a "request" costs now

- **Unit:** tokens, not requests. Each interaction is billed as input + output + cached tokens at the per-model price, converted to credits. *"A quick question in Copilot Chat using a lightweight model might cost a fraction of an AI credit."* Agentic features "can involve multiple model calls within a single task" ([billing doc](https://docs.github.com/copilot/concepts/billing/usage-based-billing-for-individuals)).
- **Chat turn:** one model call. Its input is your prompt plus the system prompt, tool definitions, attached files and the **whole conversation history**. Long threads therefore cost more per turn ([optimize chat usage](https://docs.github.com/en/copilot/tutorials/optimize-chat-usage)).
- **Agent step:** every loop iteration (model → tool call → result → model) is another billed model call. Tool *execution* itself (running pytest, reading a file) is free, but its **output becomes input tokens** for the next call. Subagents are extra calls.
- **Caching:** cached input is billed at about 10% of the normal input price. Switching model, reasoning level or tool set mid-session, or returning after the cache TTL (1 h for most models), invalidates the cache ([optimize AI usage](https://docs.github.com/en/copilot/tutorials/optimize-ai-usage)).
- **Free background calls:** utility models (chat titles, commit messages, intent detection) "do not consume … tokens for usage-based billing" ([utility models](https://docs.github.com/en/copilot/concepts/models/utility-models)). Completions and NES are never billed in credits; on Free they are capped by count instead.
- **Discounts are paid-only:** the 10% Auto discount and the 30% Fusion discount (until 2026-11-30) apply only to paid plans ([billing doc](https://docs.github.com/copilot/concepts/billing/usage-based-billing-for-individuals)).

### 1.3 Models in Free

| Question | Answer | Source |
|---|---|---|
| Model picker? | **No.** Since 2026-06-24, "Copilot Free and Student plans will now use Copilot auto model selection as the default and only model selection experience". | [changelog 2026-06-24](https://github.blog/changelog/2026-06-24-changes-to-model-selection-for-free-and-student-plans/) |
| Which models can Auto route to? | The marketing page's Free column ticks only **Claude Haiku 4.5** and **GPT‑5 mini** ("Access to Haiku 4.5, GPT-5 mini, and more"). **However, the docs list GPT‑5 mini as retired on 2026‑10‑19** (successor: "latest GPT Luna model"), so that page is stale. The docs' Auto pool for Chat contains GPT‑5.6 Luna/Sol/Terra, GPT‑6 Astra/Luna/Sol, GPT‑6.1 Sol, Claude Haiku 4.5, Claude Opus 4.8/5/5.5, Claude Sonnet 5/5.5, Gemini 3.8 Flash, and MAI‑Code‑1.1‑Flash. Auto excludes "models not available in your plan", and **GitHub publishes no per-plan list for Free.** Realistic expectation: lightweight models, i.e. GPT‑6 or GPT‑5.6 Luna, Claude Haiku 4.5, Gemini 3.8 Flash, and MAI‑Code‑1.1‑Flash **[est/verify]**. | [plans page](https://github.com/features/copilot/plans) (parsed 2026‑11‑07); [supported models](https://docs.github.com/en/copilot/reference/ai-models/supported-models); [auto selection](https://docs.github.com/en/copilot/concepts/auto-model-selection) |
| How to see the model used | Hover over the response in VS Code; it shows the model and credits. Auto "generally doesn't switch models mid-conversation". | [VS Code optimize usage](https://code.visualstudio.com/docs/agents/guides/optimize-usage.md); changelog 2026‑06‑24 |
| Evaluation models | Auto may serve unnamed "evaluation models" to individual plans. GitHub warns they "may perform worse … on security-related" prompts. Opt-out path: Settings → **AI controls** → "Evaluation models in Copilot auto model selection" → Disabled. Recommend that students disable it. | [supported models](https://docs.github.com/en/copilot/reference/ai-models/supported-models) |
| Prices of likely Free models ($/1M tokens, in / cached / out) | GPT‑6 Luna 0.10 / 0.01 / 0.50; GPT‑5.6 Luna 0.20 / 0.02 / 1.20; MAI‑Code‑1.1‑Flash 0.20 / 0.02 / 1.20; Gemini 3.8 Flash 0.75 / 0.075 / 3.75 (promotional **until 2026‑12‑31**); Claude Haiku 4.5 1.00 / 0.10 / 5.00 (cache write 1.25). | [models and pricing](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing) |

**Timeline and announced changes:**

| Date | Change |
|---|---|
| 2026‑03‑12 | Student plan created; premium models removed from Student self-selection ([#189268](https://github.com/orgs/community/discussions/189268)) |
| 2026‑04‑20 | Sign-ups paused for Pro/Pro+/Student; **Free stayed open** ([#192963](https://github.com/orgs/community/discussions/192963)) |
| 2026‑04‑24 | Training on Free/Pro/Pro+ interaction data by default (§3) |
| 2026‑06‑01 | AI credits replace premium requests for all plans |
| 2026‑06‑17 | Student/Pro sign-ups reopened gradually |
| 2026‑06‑24 | Auto-only for Free/Student |
| 2026‑09‑01 to 10‑19 | Model retirements, including GPT‑5 mini, GPT‑5.4 mini and Gemini 3.7 Flash |

**I found no announced change to Free before Feb 2027.** Two things could still move costs:

- Gemini 3.8 Flash promotional pricing ends on 2026‑12‑31. If Auto routes Free traffic there, the same work could cost more credits from January.
- GitHub says allowances and models "may change over time".

**[verify] in January.**

---

## 2. Features in Free (VS Code / Codespaces)

**VS Code has a new concept: harnesses.** VS Code now separates the **harness** (selected with the **Session Target** control: *Copilot*, *Local*, *Claude*, *Codex*, *Cloud*) from the **agent** (*Ask*, *Agent*, *Plan*, or a custom agent) and from the **model** (*Auto*) ([harnesses](https://code.visualstudio.com/docs/agents/run/agent-harnesses.md)). The "Edit" mode is no longer among the built-in agents. Several course-relevant features exist only in the **Local** harness: notebook tools and prompt files. This matters for exercise design.

| Feature | Free? | Notes / how it consumes quota | Source |
|---|---|---|---|
| Inline completions | **Limited: 2,000/month** | Counted, not credit-billed. A student who codes a lot across several courses can exhaust this in 1–2 weeks **[est]**. | [plans](https://docs.github.com/en/copilot/get-started/plans) |
| Next edit suggestions | **Yes (limited)** | Part of "inline suggestions", so presumably inside the 2,000 **[verify]**. | same |
| Chat in IDE (Chat view, Quick Chat, inline chat `Ctrl+I`, slash commands) | **Yes** | Credits per turn. | same |
| Ask agent | **Yes** | Read-only tools; the cheapest way to chat. | [harnesses](https://code.visualstudio.com/docs/agents/run/agent-harnesses.md) |
| Agent (agent mode) | **Yes** ("Agent mode … Free: Included") | Multiple billed model calls per task; the main credit sink. | [plans page](https://github.com/features/copilot/plans) |
| Plan agent (`/plan`) | **Yes** | Read-only research plus a plan, then hand-off. Cheaper than letting Agent explore. | [planning](https://code.visualstudio.com/docs/agents/run/planning.md) |
| Copilot "Chat skills in IDEs" | **No** | Docs: "Copilot Chat skills in IDEs (Not available in Copilot Free)". Probably refers to Agent Skills (`SKILL.md`) **[verify]**. | [plans](https://docs.github.com/en/copilot/get-started/plans) |
| Notebooks: inline chat in a cell | **Yes** | `Ctrl+I` in a cell → diff → **Accept and Run**. One credit-billed call; cheap. | [notebooks with AI](https://code.visualstudio.com/docs/agents/guides/notebooks-with-ai.md) |
| Notebooks: "Generate" cell | **Yes (experimental)** | Controlled by `notebook.experimental.generate`. | same |
| Notebooks: agent creates, edits and runs cells | **Yes**, in a **Local** agent session | The docs say: start a **Local** agent session; notebook-specific tools; `/newNotebook`. Supports kernel variables via `#` and "Add Cell Output to Chat". Large outputs inflate tokens. | same; [cheat sheet](https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet.md) |
| `.github/copilot-instructions.md`, `AGENTS.md`, `.github/instructions/**/*.instructions.md` | **Yes** ("Repository and personal custom instructions") | Read by the Copilot and Local harnesses. Local also reads `CLAUDE.md`. Instructions are added to every request, so keep them short. | [instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference.md) |
| Prompt files `.prompt.md` | **Yes** (plan table) | **VS Code runs them only in Local harness sessions**; in other harnesses use skills. | [prompt files](https://code.visualstudio.com/docs/agent-customization/prompt-files.md) |
| Custom agents `.github/agents/*.agent.md` (formerly "chat modes") | **Yes** ("Custom instructions and agents") | The `tools:` list restricts tools, e.g. a read-only "tutor" agent. | [custom agents](https://code.visualstudio.com/docs/agent-customization/custom-agents.md) |
| MCP servers | **Yes** | Tool definitions and outputs add tokens; enable only what is needed. | [plans](https://docs.github.com/en/copilot/get-started/plans) |
| BYOK / local models (Ollama extension, API keys) | **Yes, even without any plan** (Local harness) | Chat only. No completions, semantic search or embeddings via BYOK. Not billed by GitHub. | [language models](https://code.visualstudio.com/docs/agent-customization/language-models.md) |
| Copilot CLI (`copilot`) | **Yes** ("Copilot CLI: Free – Included") | Consumes credits. Supports `/plan`, `/compact`, `/context`, and an AI-credit session limit. npm install needs Node ≥ 22. | [CLI install](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli) |
| Copilot Chat on github.com / Mobile | **Yes** | Same credit pool. | [plans](https://docs.github.com/en/copilot/get-started/plans) |
| Copilot code review | **Limited** | Only "Review selection" in VS Code. No PR reviews. | same |
| Cloud agent / "Copilot in the cloud" (assign issue → PR, Cloud sessions) | **No** | Student: yes. | same |
| Third-party agents (Claude, Codex via Copilot) | **No** | Student: no either. | same |
| PR summaries | **No** | Student: yes. | same |
| Copilot in Codespaces | **Same as desktop** | No Copilot-specific difference documented. Copilot works in the web and desktop clients ([docs](https://docs.github.com/en/codespaces/reference/using-github-copilot-in-github-codespaces)). The newer Agent-Host features (Agents window, Copilot harness background sessions, Dev Container sessions) are partly desktop-only. **Test the Copilot harness in browser Codespaces in January [verify]**; the Local harness is the safe default. | [agent host](https://code.visualstudio.com/docs/agents/concepts/agent-host.md) |
| Codespaces quota (personal account, GitHub Free) | **120 core-hours + 15 GB-month per month** = 60 h on a 2-core machine | GitHub Pro, which verified students get through Education: 180 core-h + 20 GB. | [Codespaces billing](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces) |

**Known notebook quirks.** These are agent-mode issues reported in 2026, not specific to Free:

- the notebook edit tool reports success but nothing is written;
- cells go blank or grey after an agent edit;
- the in-memory notebook overrides what is on disk;
- "Timed out waiting for cell operations".

Sources: [vscode#314852](https://github.com/microsoft/vscode/issues/314852), [vscode#344849](https://github.com/microsoft/vscode/issues/344849), [vscode-jupyter#17373](https://github.com/microsoft/vscode-jupyter/issues/17373), [community#167363](https://github.com/orgs/community/discussions/167363).

Teaching consequences:

- keep exercise notebooks small, and **clear outputs before agent work**;
- prefer agent work on `.py` modules with notebooks as thin drivers;
- always **Restart & Run All** after agent edits;
- reload the window if edits do not appear.

---

## 3. Eligibility, privacy, Free vs Student

### 3.1 Eligibility (Czech students)

- **Account:** a personal GitHub account. Free is auto-enrolled when you sign in to Copilot in VS Code without a plan ([VS Code setup](https://code.visualstudio.com/docs/setup/copilot.md)). Free is unavailable to users who hold an org/enterprise Copilot seat.
- **EU/CZ:** I found no regional restriction for Czechia. GitHub's general sanctions-based restrictions apply.
- **Age:** GitHub's Terms of Service set 13+. Czech law sets the age of digital consent at 15 (Act 110/2019). Not an issue for bachelor students, but note it. No Copilot-specific age rule was found.
- **2FA:** not a Copilot Free requirement as such. However, GitHub requires 2FA for accounts that contribute code, and **GitHub Education requires 2FA**, so have everyone enable it in week 1.

### 3.2 Data use and training

From **2026‑04‑24**, for Copilot **Free**, Pro, Pro+ and Max, GitHub "may use your interactions … inputs, outputs, code snippets, and associated context … to train and improve AI models". This includes snippets from private repos while Copilot is in use, and the data may be shared with Microsoft.

**Opt-out:** github.com → avatar → **Copilot settings** → "Allow GitHub to use my data for AI model training" → **Disabled** ([manage policies](https://docs.github.com/en/copilot/how-tos/manage-your-account/manage-policies); [blog](https://github.blog/news-insights/company-news/updates-to-github-copilot-interaction-data-usage-policy/); [FAQ #188488](https://github.com/orgs/community/discussions/188488)).

Notes:

- The Student plan is not in the "who can use" list for this policy, i.e. it is exempt. Secondary sources confirm this.
- Some users report not finding the toggle on the page, so show it live in week 1.
- Also set "Suggestions matching public code" → Block (optional), and **Evaluation models → Disabled** (under *AI controls*).
- VS Code telemetry is separate: `telemetry.telemetryLevel: off`.

### 3.3 Free vs Student (for the course README)

| | **Copilot Free** | **Copilot Student** (GitHub Education) |
|---|---|---|
| Cost / who | $0, any personal account | $0, verified students; eligibility re-checked monthly |
| Completions | 2,000/month | **Unlimited** |
| AI credits | Unpublished allowance | **200/month** ("Copilot Student plan will now receive 200 monthly included usage AI Credits", staff post, effective 2026‑06‑01; the docs give no number) ([#189268](https://github.com/orgs/community/discussions/189268)) |
| Models | Auto only | Auto only |
| Agent mode, Ask/Plan, MCP, instructions, custom agents, CLI | Yes | Yes |
| Code review | "Review selection" in VS Code only | Yes (PR reviews) |
| Cloud agent, PR summaries | No | Yes |
| Training on interaction data | **On by default; opt out** | Not applied |
| Codespaces quota (account plan) | 120 core-h + 15 GB | 180 core-h + 20 GB (GitHub Pro via the Education pack) |
| Activation | Instant | Verification plus activation; benefits "can take several days" ([students how-to](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-students)) |

**Suggested README line:** *"Every AI exercise is designed to fit in Copilot Free. If you verify as a student (GitHub Education, apply in week 1), you get unlimited completions, a known 200-credit monthly allowance, and no training on your data."*

---

## 4. Practical budget

### 4.1 Cost per interaction

These are my estimates from the published per-token prices in §1.3 and typical VS Code context sizes **[est]**:

| Interaction | Tokens | GPT‑6 Luna | MAI Flash | Gemini 3.8 Flash | Haiku 4.5 |
|---|---|---|---|---|---|
| **Ask turn**, short thread | ~20k in (system + tools + 1 file), ~1k out | ~0.3 cr | ~0.5 cr | ~2 cr | ~3 cr |
| **Inline chat** in a cell / selection | ~5–8k in, ~0.5k out | ~0.1 | ~0.2 | ~0.7 | ~1 |
| **Follow-up turn** in a 10-turn thread | ~40k in (mostly cached), ~1k out | ~0.2 | ~0.3 | ~1 | ~1.5 |
| **Small agent session** (10–20 calls, context 25–50k, ~80% cached, ~15k out) | ~600k in total | ~3 cr | ~4 cr | ~18 cr | ~25–30 cr |
| Agent session on a notebook with outputs or a big file, or one that fails and retries | 2–5× the above | ~10 | ~10 | ~50 | **60–150** |

Since Auto picks the model, plan with the **pessimistic column (Haiku-class)**: **Ask turn ≈ 3 credits; agent session ≈ 30 credits.** Third-party guides quote 1–5 credits per quick question and 50–200+ credits per multi-file agent task, but on stronger models ([codercops](https://blog.codercops.com/blog/github-copilot-ai-credits-pricing-2026)) [3rd].

### 4.2 Semester budget

The Free allowance is unknown, so here are three scenarios **[est]**. The assumption is that the course gets about 60% of the student's allowance, with the rest going to other courses and personal use. The table counts 4 weeks per month.

| Free allowance A (credits/month) | Course share/month | **Per week** | ≈ Ask turns/week (at 3 cr) | ≈ Agent sessions/week (at 30 cr) |
|---|---|---|---|---|
| 50 (pessimistic) | 30 | **7.5** | 2–3 | 0.25 |
| 100 (central guess) | 60 | **15** | 5 | 0.5 |
| 200 (= Student) | 120 | **30** | 10 | 1 |

### 4.3 Recommended per-week AI budget for course exercises

Design every week's AI part to fit in **≤ 15 credits**, verified in January (§4.4). Concretely:

- **Regular weeks:**
  - ≤ **6 Ask/inline-chat turns**: explain, critique, find the error, generate tests or edge cases;
  - plus unlimited thinking and verification **without** AI;
  - **no agent mode**.
- **Agent weeks** (about 4 per semester, e.g. refactor + tests, profiling/optimisation, project kick-off, notebook→module):
  - **1 agent session** of about ≤ 15 model calls, Plan first;
  - ≤ 2 Ask turns that week.
- **Completions:**
  - For Free users, recommend switching auto-trigger off outside AI weeks: `"github.copilot.enable": {"*": false}`, toggled from the status bar.
  - Otherwise 2,000/month is easy to burn across several courses.
  - In AI-free weeks it is pedagogically required anyway.
- **Whole semester (13 weeks):** about 60 Ask turns + 4 agent sessions ≈ **~300 credits ≈ 75 credits/month**. That is safe on Student. On Free it depends on A; if A turns out to be < 100, cut the agent sessions to teacher demos plus pair work (one student drives).

**Quota-saving techniques to teach** (all from GitHub/VS Code guidance, plus the course angle):

1. **Ask before Agent; Plan before Agent.** Read-only agents use fewer tool loops. Write the plan yourself, then let Agent execute a well-specified step.
2. **One well-specified prompt.** State the task, files, constraints (NumPy 2.4, no new deps), and *stopping condition* ("done when `pytest tests/test_x.py` passes; do not edit tests"). GitHub's own doc says this reduces agent runs ([optimize AI usage](https://docs.github.com/en/copilot/tutorials/optimize-ai-usage)).
3. **Small context.**
   - Attach one file or selection, not `#codebase`.
   - Close irrelevant tabs.
   - Clear notebook outputs.
   - `.gitignore` data and outputs.
   - Keep `AGENTS.md` short (it is sent every time).
   - Disable unused MCP tools via **Configure Tools**.
4. **New chat per task**; `/compact` in long threads. Don't switch reasoning or tools mid-session, because that breaks the cache.
5. **Verify locally, not with more prompts.** Run pytest, `python -W error::DeprecationWarning`, Restart & Run All, a convergence plot. Paste only the *relevant* error lines back.
6. **Inline chat for local edits.** It is cheaper than a Chat view thread.
7. **Check the cost.** Hover a response for its cost; check the status dashboard weekly; run `/chronicle:cost-tips`.
8. **CLI:** set an AI-credit session limit and use `/context`.

### 4.4 Calibration method for the teacher (January, ~30 min)

1. Make a fresh GitHub account (or use a student volunteer's) with Copilot Free, in the course Codespace.
2. Run the week-3 Ask exercise and one agent exercise exactly as written.
3. After each turn, hover the response to read the **credits per turn** and the model, and read the **% used** in the Copilot status dashboard.
4. Compute **allowance A ≈ credits used ÷ fraction used**. Fix the weekly budget from that.
5. Repeat after 1 Feb (Gemini pricing change) and on the 1st of March.

Optionally, the teacher can get Copilot Pro free as a verified teacher ([teachers](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-teachers-and-os-maintainers)). That gives a model picker for demos, but **all exercises must be tested on Free**.

### 4.5 Fallbacks when a student runs out mid-month

| Option | Works for | Caveat |
|---|---|---|
| Wait for the 1st, 00:00 UTC | Everything | Up to 4 weeks. Completions stop only if the 2,000 are also gone. |
| **Apply for Copilot Student** (recommended in week 1 anyway) | Everything | Activation takes days. Free can't buy credits; Pro at $10 is never required. |
| **BYOK in the Local harness** | Chat and agent (no completions) | VS Code: **Chat: Manage Language Models** → Ollama extension for a local model, or a provider API key. Local models are not feasible in a 2–4-core Codespace; use a desktop with ≥ 16 GB RAM. A free-tier cloud API (e.g. Google AI Studio) trains on the data, so mind the privacy rules. |
| **Codex harness with a free ChatGPT account** | Agent | Experimental Agent Host integration ("A free ChatGPT account is sufficient", [harnesses](https://code.visualstudio.com/docs/agents/run/agent-harnesses.md)). ChatGPT Free limits and training defaults apply. Mainly desktop VS Code **[verify in Codespaces]**. |
| Browser chat (M365 Copilot Chat via the VŠB account, ChatGPT/Claude/Gemini free) | Explanation and critique tasks | Copy-paste workflow; no workspace tools. |
| Pair with a classmate / the teacher's demo machine | In-class agent exercises | Fine pedagogically: one drives, one verifies. |
| Do it without AI | Everything | Course rule: every AI-assisted task must be solvable without AI. |

---

## 5. Teaching-relevant behaviour of the Free models

The models are lightweight-class: GPT‑5/6 Luna, Claude Haiku 4.5, Gemini Flash, and MAI‑Code Flash. GitHub's own model comparison describes them as "Fast help with simple or repetitive tasks" and "lightweight coding questions" ([model comparison](https://docs.github.com/en/copilot/reference/ai-models/model-comparison)). Expect the failure modes from `02_ai_landscape.md` §1.3 **more often** than with frontier models.

| Behaviour | What to expect | Exercise / mitigation |
|---|---|---|
| **Outdated NumPy/SciPy APIs** | Training cutoffs predate recent releases. For example, Claude Haiku 4.5's reliable knowledge cutoff is early 2025 (from memory, **[verify]**), before NumPy 2.4 (Dec 2025) removed `np.trapz` and `np.in1d`. Expect `np.trapz`, `np.float_`, `scipy.fftpack`, `csr_matrix` with `*`, `simps`/`cumtrapz`. API-evolution study: 42.6% executable without docs ([arXiv 2604.09515](https://arxiv.org/abs/2604.09515)). | Put version pins in `AGENTS.md`; run with `-W error::DeprecationWarning`; "spot the removed API" exercise. |
| **Auto routing is nondeterministic** | The same prompt may hit different models on different days; there is no picker to reproduce a result. | Grade the student's verification, not the AI output. Ask students to record the model shown on hover. |
| **Editing tests / loosening tolerances** | Weaker agents more readily make tests pass by changing the asserts or `atol`. | Put "Never modify files in `tests/`" in `AGENTS.md`, plus a stopping condition. A read-only reviewer custom agent. Check `git diff tests/` as a grading step. |
| **Shallow numerics** | Naive variance, `inv(A)@b`, explicit RK on stiff problems, `==` on floats; "Is this correct?" invites sycophancy. | "Find the error" prompts; independent oracles (analytic solution, convergence order). |
| **Notebook agent quirks** | Silent failed edits, stale in-memory state, token blow-up from outputs (§2). | Agent work on `.py`; clear outputs; Restart & Run All; Local harness for notebook tools. |
| **Short context discipline** | Small models degrade sooner in long threads; VS Code auto-summarises older context. | New chat per task; one well-specified prompt. |
| **Evaluation models** | Unnamed test models may be served via Auto. | Disable them in AI controls (§1.3). |

---

## 6. Setup checklist and 5-minute verification

### 6.1 Student setup (Codespaces, UI names as of VS Code ≥ 1.120)

1. **GitHub account**, using an @vsb.cz email as a secondary address. Enable **2FA** (Settings → Password and authentication).
2. **Copilot privacy:** github.com → avatar → **Copilot settings**.
   - "Allow GitHub to use my data for AI model training" → **Disabled**.
   - Optional: "Suggestions matching public code" → Block.
   - Settings → **AI controls** → "Evaluation models in Copilot auto model selection" → **Disabled**.
3. *(Recommended)* Apply for **GitHub Education** at https://github.com/settings/education/benefits. Activate **Copilot Student** when it is approved. Until then you are on Free. If only paid options show, **don't buy**; wait.
4. Open the course repo → **Code → Codespaces → Create codespace** (2-core). The devcontainer installs Python, Jupyter and the Copilot Chat extension.
5. In the Codespace, hover the **Copilot icon in the Status Bar** → **Use AI Features** / sign in with GitHub. Without a plan this enrols you in **Copilot Free**.
6. Open the **Chat view** (`Ctrl+Alt+I`) → **New Chat (+)**. In the chat input, pick:
   - **Session Target:** *Local* for notebooks/prompt files, or *Copilot*;
   - **Agent:** *Ask*;
   - **Model:** *Auto* (the only option);
   - **Permissions:** *Manual*.
7. Optional, for AI-free weeks: Status Bar Copilot menu → disable inline suggestions, or set `"github.copilot.enable": {"*": false}`.
8. Optional CLI (Node ≥ 22): `npm install -g @github/copilot` → `copilot` → `/login`. In Codespaces the preset repo-scoped `GITHUB_TOKEN` may be picked up and fail; use `/login` or `unset GITHUB_TOKEN` **[verify]**.

### 6.2 Teacher's 5-minute in-class check (≈ 1–3 credits per student)

| Step | Student does | Pass criterion |
|---|---|---|
| 1 (30 s) | Hover the Copilot icon → status dashboard | Shows signed in, plan *Free* or *Student*, and a % used |
| 2 (60 s) | In `check.py` type `def trapezoid_rule(f, a, b, n):` + Enter | Grey ghost-text suggestion appears (completions work) |
| 3 (90 s) | Chat → **Ask** → *Auto*: "Using only this repository's instructions, which NumPy version must I target and what is forbidden in tests/?" | Answer quotes `AGENTS.md` (shown under references), so instructions load and chat works |
| 4 (30 s) | Hover the response | Model name + credit cost visible; the student notes both |
| 5 (60 s) | Open `check.ipynb`, put the cursor in a cell, `Ctrl+I`: "vectorise this loop" → **Accept and Run** | Notebook inline chat works; the cell runs on the course kernel |
| 6 (30 s) | Show github.com Copilot settings | Training toggle = Disabled |

Students who fail step 1 usually have the wrong GitHub account in VS Code (Accounts menu → sign out and in), or hold an org Copilot seat.

---

## 7. Corrections and extensions to `02_ai_landscape.md` §4 (Nov 2026)

| 02 §4 says | Correction / extension |
|---|---|
| Copilot Free: "2,000 completions/month, limited chat and agent mode, CLI … small credit allowance; no cloud agent" | **Confirmed.** Add: the allowance is unpublished, there is **no flex or extra-credit purchase**, and **no fallback model** at the limit (chat stops until the 1st, 00:00 UTC). Code review is limited to "Review selection"; there are no PR summaries; "Chat skills in IDEs" are not available. |
| Student credits "reported as 200 … (official docs give no number)" | Still true: the 200 comes from staff post #189268 (effective 2026‑06‑01); the docs still give no number. |
| Codespaces "for verified students: 180 core-hours + 20 GB" | Correct for GitHub Pro (Education). **Free personal accounts: 120 core-h + 15 GB = 60 h on 2-core.** Relevant now that Free is the baseline. |
| Free trains "unless opted out (Settings → Copilot → Privacy)" | The setting is "Allow GitHub to use my data for AI model training" in **Copilot settings**. Also disable **Evaluation models** under **AI controls**. Student is exempt. |
| Free "Auto model only" | Confirmed (changelog 2026‑06‑24). The marketing page's "Haiku 4.5, GPT‑5 mini" is stale: GPT‑5 mini was retired on 2026‑10‑19. |
| Devcontainer: `chat.useAgentsMdFile`, `github.copilot.chat.codeGeneration.useInstructionFiles` | VS Code now resolves instructions **per harness**. `AGENTS.md` and `.github/copilot-instructions.md` are read by the Copilot and Local harnesses; `CLAUDE.md` only by Local/Claude. The old settings are harmless but may be obsolete **[verify]**. **Prompt files run only in the Local harness**, so for portable reusable workflows prefer custom agents (`.github/agents/*.agent.md`), or skills where the plan allows them. |
| Notebook agent use (implicit) | VS Code docs specify a **Local** agent session for notebook create/edit/run tools. |
| Fallbacks: "local Ollama model" | Extend: VS Code BYOK works **without any Copilot plan** in the Local harness. Use the **Ollama extension**, since the built-in Ollama provider is deprecated. It gives no completions. The experimental **Codex harness with a free ChatGPT account** is another fallback. |
| Copilot CLI in Codespaces auth "[verify]" | The CLI reads `COPILOT_GITHUB_TOKEN`, then `GH_TOKEN`, then `GITHUB_TOKEN`. The Codespaces token lacks "Copilot Requests", so use `/login`. Still [verify]. |

---

### Source list (all accessed 2026‑11‑07)

**GitHub docs:**
- [Plans](https://docs.github.com/en/copilot/get-started/plans)
- [Usage-based billing for individuals](https://docs.github.com/copilot/concepts/billing/usage-based-billing-for-individuals)
- [Models and pricing](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)
- [Supported models](https://docs.github.com/en/copilot/reference/ai-models/supported-models)
- [Auto model selection](https://docs.github.com/en/copilot/concepts/auto-model-selection)
- [Usage limits](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/usage-limits)
- [Utility models](https://docs.github.com/en/copilot/concepts/models/utility-models)
- [BYOK](https://docs.github.com/en/copilot/concepts/models/bring-your-own-key)
- [Manage policies](https://docs.github.com/en/copilot/how-tos/manage-your-account/manage-policies)
- [Students](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-students)
- [CLI install](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli)
- [Optimize AI usage](https://docs.github.com/en/copilot/tutorials/optimize-ai-usage)
- [Codespaces billing](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)
- [Feature matrix](https://docs.github.com/en/copilot/reference/copilot-feature-matrix)

**GitHub changelog, blog and community posts:**
- [Marketing plans page](https://github.com/features/copilot/plans)
- [Changelog 2026‑06‑24](https://github.blog/changelog/2026-06-24-changes-to-model-selection-for-free-and-student-plans/)
- [Changelog 2026‑06‑01](https://github.blog/changelog/2026-06-01-updates-to-github-copilot-billing-and-plans/)
- [Blog 2026‑04‑27](https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/)
- Community discussions [#189268](https://github.com/orgs/community/discussions/189268), [#192963](https://github.com/orgs/community/discussions/192963), [#197089](https://github.com/orgs/community/discussions/197089), [#188488](https://github.com/orgs/community/discussions/188488)

**VS Code docs:**
- [Setup](https://code.visualstudio.com/docs/setup/copilot.md)
- [FAQ](https://code.visualstudio.com/docs/agents/agent-troubleshooting/faq.md)
- [Harnesses](https://code.visualstudio.com/docs/agents/run/agent-harnesses.md)
- [Notebooks](https://code.visualstudio.com/docs/agents/guides/notebooks-with-ai.md)
- [Optimize usage](https://code.visualstudio.com/docs/agents/guides/optimize-usage.md)
- [Language models / BYOK](https://code.visualstudio.com/docs/agent-customization/language-models.md)
- [Instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference.md)
- [Prompt files](https://code.visualstudio.com/docs/agent-customization/prompt-files.md)
- [Custom agents](https://code.visualstudio.com/docs/agent-customization/custom-agents.md)

**Uncertainties:**
- the Free credit allowance;
- the exact Auto model pool for Free;
- whether NES count toward the 2,000;
- whether "Chat skills" means Agent Skills;
- Copilot-harness availability in browser Codespaces;
- CLI token behaviour in Codespaces.

All are marked [verify]; check them in January using §4.4.
