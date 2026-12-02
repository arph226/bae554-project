# Innovation Center Weekly Merchandise Report

**BAE 554 Final Project · Fall 2026 · Abby Phillips**

> **How to use this template:** copy it into your repository as `README.md`. Keep the section headings and their order. Replace every `[bracketed]` prompt and delete the guidance lines that start with `>`. Word ranges are for the prose in each section; tables and code blocks don't count.

[One-sentence summary: what your agent does and for whom.]

- Project page (optional): [link or delete this line]
- Demo video (only if absent on 12/4): [link or delete this line]

---

## 1. Task

**Task:** The agent reads an Excel export of Innovation Center merchandise requests and prepares a weekly action report for engineering student organizations. It shows what still needs to be allocated, what should be ordered, and which requests need follow-up.

**User:** The Innovation Center coordinator uses the report to prepare the weekly worklist and identify decisions that need input from staff or student organizations.

**Why an agent:** The coordinator can ask for a full report or focus on one item, deadline, or request. Hermes interprets the question and presents the relevant actions, while a read-only Python parser filters rows and calculates quantities consistently. Missing stock, conflicting quantities, or unclear approval can change the appropriate response.

**Done criterion:** The report names the reporting week, ties each action to a request or source row, and preserves the workbook’s quantities and approval status. It recommends purchases only for documented shortages on approved requests and identifies missing information that needs human review.

## 2. Agent and model
> 75–150 words.

| Item | Your answer |
|---|---|
| Harness | Hermes Desktop with a local Ollama backend |
| Model | `qwen3.5:2b` |
| Size | 2B parameters (model designation) |
| Quantization | [e.g., Q4_K_M] |
| Runs on | [your laptop / lab machine / cloud, with justification if cloud] |

**Why this model:** [Capability, speed, memory, or tool-calling reliability. Mention anything you tested.]

## 3. Skill

- **Skill file:** [`skill/SKILL.md`](skill/SKILL.md)
- **Triggers when:** The user asks what merchandise engineering student organizations need this week, what remains to be allocated, what should be ordered, or which Innovation Center requests need follow-up. Direct invocation has produced a report. Automatic selection from a plain-language request remains unverified.
- **Should not trigger when:** The user asks for general merchandise design advice, such as choosing colors for a club logo.
- **Stops and asks a person when:** The workbook cannot be opened, or missing or conflicting quantities, stock, approval, or deadlines affect a recommendation. It continues reviewing unaffected requests. Placing an order or editing the workbook requires separate authorization.
- **Scripts and references:** [`tools/parse_merch.py`](tools/parse_merch.py) reads Excel in read-only mode, filters requests, calculates balances and documented shortages, and generates the report tables.

## 4. Tools and autonomy

| Tool or action | Autonomy | Reason |
|---|---|---|
| Read the supplied workbook and calculate balances | Autonomous | The parser opens the source read-only and returns referenced quantities. |
| Draft the summary | Autonomous | The coordinator reviews the finished report. |
| Recommend a purchase | Suggest-only | Requires documented approval and shortage. |
| Place orders, approve requests or edit source data | Ask-before-acting | Requires a separate human decision and authority. |
> A table. Code goes in [`tools/`](tools/).

| Tool or action | What it does | Built-in or custom | Autonomy level | Why this level |
|---|---|---|---|---|
| [name] | [description] | [built-in / custom] | [suggest-only / ask-before-acting / autonomous] | [reason] |
| [name] | | | | |

## 5. Evaluation
> 200–400 words plus the results table. Code goes in [`eval/`](eval/); saved runs in [`traces/`](traces/).

**How I ran the cases:** The routine demonstration was run in Hermes and scored manually. The model and temperature for that historical run were not captured. For the graded evaluation, the configured model is `qwen3.5:2b` with Ollama model temperature `1.0`. The plan is to run each case three times in fresh Hermes Desktop chats and record the exact prompt, model, temperature, tool calls, and response. The graded repeats are pending.

**Test cases:** [Where they are, e.g., `eval/cases.json`. Total cases; which are edge cases; which should escalate or refuse.]

**Programmatic checks:**

| Check | What it tests | Returns None when | Tested on (pass / fail example) |
|---|---|---|---|
| [check_name] | [question it answers] | [cases it doesn't apply to] | [which hand-built runs] |
| [check_name] | | | |

**Results** (passes / runs for each case; mark inconsistent cases with `!`):

| Case | Type | Quantity accuracy | Action correctness | Overall |
|---|---|---|---|---|
| [Routine demo (C01/C02)](traces/routine-report-demo.json) | Normal | 1/1 | 1/1 | Correct allocation and purchase decisions. |
| [C01 follow-up](traces/c01-stock-coverage.json) | Normal | 1/1 | 1/1 | Correct stock and no-purchase decision. Automatic skill selection observed. |
| [C01 restored workflow](traces/c01-restored-code-execution.json) | Normal | 1/1 (C01) | 1/1 (C01) | Automatic skill selection and parser execution passed. Extra hoodie claims were inaccurate. |
| [C02 before focused reporting](traces/c02-before-focused-report.json) | Normal | 1/1 (core counts) | 0/1 | Parser dates and purchase recommendation were correct. Hermes misstated the week and claimed the recommended order was placed. |
| C01–C10 graded repeats | Normal / edge / escalate | Pending | Pending | Three recorded runs per case still needed |

**Summary:** Quantity accuracy checks the reported figures. Action correctness checks whether a coordinator could follow the recommendation without placing an unnecessary order, missing overdue work, or acting on missing information. Both manually scored examples passed the applicable quantity and action checks. The routine demo correctly separated T-101's allocation from T-102's purchase. The C01 follow-up correctly recommended using stock and logged automatic skill selection. Missing source references and omitted fields are documented as report quality observations. The older demo lacks full run metadata, and the C01 follow-up reused a chat, so neither is counted toward the graded repeats. There is not yet enough evidence to classify cases as reliable or inconsistent.

## 6. Failure discussion
> 250–450 words.

### Failure 1: Report grounding (C01 and C02)

- **Trace:** [Before-and-after report evidence](traces/report-grounding-evidence.md) (manually captured report output).
- **What the model saw:** The run used the synthetic routine workbook. Its source rows showed T-101 with 20 shirts requested and 12 allocated, and T-102 as approved with 10 hoodies left to allocate. The original tool output was not captured.
- **What it did:** Hermes reported 5 shirts left to allocate for T-101 instead of 8. It correctly recommended ordering 5 hoodies for T-102, but said the allocation was complete and approval was pending.
- **Step that broke:** Grounding. The report changed the allocation balance and approval status when restating the data. A coordinator could allocate too few shirts or delay an approved purchase.

### Failure 2: Contradictory action summary (C01 and C02)
- **Trace:** [Captured Hermes report](traces/failed-summary-grounding.json). This is manually captured output with the original prompt, settings, and tool calls unavailable.
- **What the model saw:** The report concerned the synthetic routine workbook. The response reproduced the correct source quantities in its tables, including 8 shirts left to allocate and 5 hoodies to order.
- **What it did:** Hermes appended a summary that called 8 shirts already allocated and described all 10 remaining hoodies as needing to be ordered, even though the order table correctly listed 5.
- **Step that broke:** Grounding in the final response. The summary confused stock and allocation, and mixed up the remaining allocation with the purchase shortage. The parser now generates the action summary from the same values as the tables. The skill tells Hermes to return both verbatim. Local regression checks verify the corrected summary, and a fresh Hermes run is still needed.

### Change I made

I moved table generation into the read-only parser and instructed the skill to return its Markdown tables verbatim. The parser now includes recorded approval, available stock, and quantities already on order. In the subsequent report, T-101 correctly showed 8 shirts left to allocate. T-102 showed Approved, 10 hoodies left to allocate, and 5 to order after accounting for 3 in stock and 2 on order. This follow-up checks the fix on one fixture. Automatic selection still requires a separate natural-language prompt and a recorded `skill_view` call. Repeated evaluation runs are also pending.

### Peer testing (12/2)
[Who tested it, the cases they wrote, what happened, and what you learned.]

## 7. Variability and safety
> 200–350 words.

**Unusual or poor-quality inputs:** [Examples you tested and how the agent handled them.]

**Escalation:** [When it hands off to a person, and how.]

**Not allowed to do, and how that's enforced:** [Toolsets, approvals, or checks. Instructions alone are not enforcement.]

**Prompt-injection risk:** [Where untrusted text enters, what it could make the agent do, and your mitigation.]

## 8. Physical-systems reflection
> 300–500 words total. Imagine your agent directing a robot, drone, sampler, pump, or dosing device. Use the robot stack from 11/30.

### 8.1 Harness responsibilities and rate
[What your agent would handle, and how often it would need to act.]

### 8.2 Lower layer
[What a VLA or classical controller would handle, and why your agent shouldn't.]

### 8.3 World model
[What you'd need a world model to predict before acting.]

### 8.4 Success detection and escalation
[How the system would know it succeeded, and when it would stop and escalate.]

## 9. How to run
> Short. Someone else should be able to reproduce your results.

```bash
# 1. Install and pull the model
[commands]

# 2. Install the skill and tools into Hermes
[commands]

# 3. Run the evaluation
[commands]
```

## Repository contents

| Folder | Contents |
|---|---|
| `skill/` | SKILL.md, scripts/, references/ |
| `tools/` | Tool code |
| `config/` | Copy of my Hermes configuration, secrets removed |
| `eval/` | Test cases, checks, checker tests, and the notebook or scripts that run them |
| `traces/` | Saved runs (JSON or JSONL) |
