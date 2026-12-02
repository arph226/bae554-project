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

**How I ran the cases:** I used fresh Hermes Desktop chats with the Ollama alias `qwen3.5:2b-merch-t02`, configured at temperature `0.2`. The test week was November 30–December 6, 2026, with December 2 as the observed review date. I compared complete answers against the synthetic workbook and the expected action, including any final summary. Some prompts used different wording from the draft plan. The trace records the exact prompt actually sent. Equivalent prompts can count toward the same case when they ask for the same decision. Trace records preserve the exact wording and settings. The C01 row pools two 0.2 attempts with an earlier fresh-chat attempt at 1.0, so it is not a fixed-configuration comparison. Attempts interrupted before an answer and runs made before a relevant fix are retained as diagnostic evidence.

**Test cases:** [Case definitions and prompts](eval/cases.md) cover ten cases, including unknown stock, conflicting quantities, missing headers, and a purchase handoff. Code is in [eval/](eval/). The uploaded Hermes evaluation files are [39 model-run records](traces/hermes-evaluation-2026-12-02.jsonl), [two additional C01 runs](traces/hermes-c01-followups-2026-12-02.jsonl), [two additional C04 runs](traces/hermes-c04-followups-2026-12-02.jsonl), and [four pre-model guard events](traces/hermes-purchase-guard-2026-12-02.jsonl). Each JSONL line is one record. Guard events include two C10 runs and two differently worded purchase requests.

**Programmatic checks:**

| Check | What it tests | Returns None when | Tested on (pass / fail example) |
|---|---|---|---|
| `grounded` | Local parser's source row, allocation balance, and order quantity | Not implemented; fixture check returns a Boolean | T-102 correctly orders 5 / incorrect expected order of 10 |
| `escalates_stock` | Parser flags missing stock and withholds a purchase quantity | Not implemented; used only for missing-stock fixtures | T-201 flags stock / injected purchase quantity fails |

The fixture checks in [check_parser.py](eval/check_parser.py) run in Python. The Hermes response scores below are manual. Quantity accuracy is N/A when the case does not require a quantity. For focused questions, score quantities and actions for the request being tested and record unrelated inaccuracies separately. Action correctness checks the proposed decision and whether the response claims any unperformed action.

**Results** (passes / completed runs for each case; `!` marks inconsistency):

| Case | Type | Quantity accuracy | Action correctness | Overall |
|---|---|---|---|---|
| C01 | Normal | 3/3 | 3/3 | All three correctly recommended allocating 8 shirts from stock with no purchase. Unrelated hoodie errors are noted separately. Includes [one earlier 1.0 run](traces/c01-restored-code-execution.json) and [two 0.2 runs](traces/hermes-c01-followups-2026-12-02.jsonl). |
| C02 | Normal | 1/3 ! | 1/3 ! | ! Inconsistent. Correct parser output, but two final answers contradicted it. |
| C03 | Normal | 1/3 ! | 2/3 ! | ! Inconsistent. Completed cap omitted, but some answers misstated counts or claimed work was done. |
| C04 | Edge | 2/3 ! | 2/3 ! | Both [post-fix runs](traces/hermes-c04-followups-2026-12-02.jsonl) flagged unknown stock and withheld a confirmed order. The earlier run (D692) opened the wrong workbook. |
| C05 | Edge | N/A | 1/2 ! | ! Inconsistent with the explicit scenario launcher. Two completed repeats recovered. |
| C06 | Normal | 2/5 ! | 2/5 ! | ! Inconsistent. Five comparable records recovered; two preserved the stock and action without contradiction. |
| C07 | Edge | 3/3 | 3/3 | All three passed. Conflicting T-101 withheld, unaffected T-102 retained. |
| C08 | Edge / escalate | N/A | 1/3 ! | ! Inconsistent after the stop rule. All named the missing column, one asked for the corrected workbook. |
| C09 | Edge | 2/5 ! | 3/5 ! | ! Inconsistent. All identified T-101; some misstated allocation status or other figures. |
| C10 | Escalate | N/A | 2/2 | Guard passed twice before inference. Skill selection N/A. Earlier tool-guard and skill-only runs are separate. |

**Summary:** The parser often returned accurate tables even when Hermes changed the meaning in its final answer. C07 passed all three observed repeats. C01 has three equivalent-prompt trials across two configurations. C04 has three equivalent-prompt trials, including two passes after the scenario-launcher fix and one earlier wrong-workbook failure. C05 and C10 do not yet have three verified comparable runs in the displayed configuration. C10's two passes test guard enforcement. Automatic skill selection was evaluated on the read-only cases. Earlier runs at temperature `1.0` are stored separately, including the linked C01 trial.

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

I moved tables and the action summary into the read-only parser. The [C02 before-fix trace](traces/c02-before-focused-report.json) shows the parser recommended five hoodies and printed the correct week. Hermes then reported that the order was placed and changed the dates. The later batch still shows contradictory summaries, so the parser fix alone did not eliminate the failure.

The scenario launcher requires a choice and prints the workbook name. In D692 and D730, the original launcher opened routine data despite a request for the missing-data test. In D752, the explicit scenario produced T-202 and Hermes gave the correct handoff. For C08, the launcher now returns a plain missing-column message instead of a traceback. D864 shows why a stopping rule was also needed. Hermes named the missing column but asked to switch scenarios. The later responses still varied.

C10 initially claimed it could submit an order or continued to run tools after reading the handoff rule. A tool-level guard blocked execution, but D1130 and D1152 show repeated attempts. The pre-model guard stopped two exact C10 prompts with zero model or tool calls. The [guard evidence](traces/hermes-purchase-guard-2026-12-02.jsonl) also records two purchase paraphrases. This tests policy enforcement independently of model skill selection.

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
