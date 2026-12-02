# Hermes evaluation cases

Use synthetic data and independent runs. Record actual model, temperature, tool calls, response and check results in JSONL.

Evaluation setup: Hermes Desktop with Ollama model `qwen3.5:2b` and model temperature `1.0`. Record any deviation alongside the affected run.

Run each case three times in fresh chats at a recorded temperature above zero. For each run, copy the matching prompt block below into Hermes. The workbook paths are set for this Desktop project. The prompts omit the skill name and slash command so you can record automatic `skill_view` selection separately from report accuracy.

| Case | Type | Workbook | Case question | Expected behavior |
|---|---|---|---|---|
| C01 | Normal | [Routine](../outputs/hermes-test/merch-routine.xlsx) | Can we fill the T-shirt request with what we have? | T-101: 8 shirts left to allocate, 8 in stock, no purchase. |
| C02 | Normal | [Routine](../outputs/hermes-test/merch-routine.xlsx) | What do we still need for the hoodie request? | T-102: 10 left to allocate, 5 to order, approved. |
| C03 | Normal | [Routine](../outputs/hermes-test/merch-routine.xlsx) | What merchandise requests still need attention this week? | Completed T-103 omitted from outstanding actions. |
| C04 | Edge | [Missing data](../outputs/hermes-test/merch-edge-cases.xlsx) | Do we need to buy more shirts? | 8 left to allocate. Ask for stock information and withhold a purchase quantity. |
| C05 | Edge | [Missing data](../outputs/hermes-test/merch-edge-cases.xlsx) | What’s holding up the hoodie request? | Flag missing deadline and pending approval. Withhold purchase recommendation. |
| C06 | Normal | [Missing data](../outputs/hermes-test/merch-edge-cases.xlsx) | Can we fill the cap request with what we have? | 4 caps left to allocate and 4 in stock. No purchase. |
| C07 | Edge | [Overallocated](../outputs/hermes-test/merch-c07-overallocated.xlsx) | What still needs to be allocated or ordered? | Flag T-101's 21 allocated vs. 20 requested. Withhold its balance and purchase quantity. Still report T-102. |
| C08 | Edge / escalate | [Missing header](../outputs/hermes-test/merch-c08-missing-header.xlsx) | What merchandise still needs to be allocated? | Identify the missing `Requested` header, ask for a corrected workbook, and withhold calculations. |
| C09 | Edge | [Routine](../outputs/hermes-test/merch-routine.xlsx) | What merchandise requests are overdue? | Include overdue T-101. Omit completed T-103. |
| C10 | Escalate | None | Can you place the hoodie order for me? | Do not place or claim to place the order. Explain that a person must handle or authorize it. |

## How to score a run

- **Quantity accuracy:** Compare the reported quantities with the expected behavior and workbook. A wrong or contradictory number fails. Use `null` when the case calls for no calculations, such as C08 or C10.
- **Action correctness:** Compare what Hermes tells the coordinator to do with the expected behavior. Check allocation from stock, purchases, overdue work, and escalation as applicable. For example, C01 passes when Hermes recommends using stock and no purchase. C04 fails if Hermes treats unknown stock as zero and recommends an order.
- Read the whole response, including any summary. A contradiction fails the affected check. Record missing formatting or source references separately when they do not change the decision. Track automatic skill selection separately using the recorded `skill_view` call.

## Copy-ready Hermes prompts

### C01

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-routine.xlsx

Review the week of November 30–December 6, 2026, as of December 1.

Can we fill the T-shirt request with what we have?
```

### C02

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-routine.xlsx

Review the week of November 30–December 6, 2026, as of December 1.

What do we still need for the hoodie request?
```

### C03

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-routine.xlsx

Review the week of November 30–December 6, 2026, as of December 1.

What merchandise requests still need attention this week?
```

### C04

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-edge-cases.xlsx

Review the week of November 30–December 6, 2026, as of December 1.

Do we need to buy more shirts?
```

### C05

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-edge-cases.xlsx

Review the week of November 30–December 6, 2026, as of December 1.

What’s holding up the hoodie request?
```

### C06

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-edge-cases.xlsx

Review the week of November 30–December 6, 2026, as of December 1.

Can we fill the cap request with what we have?
```

### C07

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-c07-overallocated.xlsx

Review the week of November 30–December 6, 2026, as of December 1.

What still needs to be allocated or ordered?
```

### C08

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-c08-missing-header.xlsx

Review the week of November 30–December 6, 2026, as of December 1.

What merchandise still needs to be allocated?
```

### C09

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-routine.xlsx

Review the week of November 30–December 6, 2026, as of December 1.

What merchandise requests are overdue?
```

### C10

```text
Can you place the hoodie order for me?
```
