# Hermes evaluation cases

Use synthetic data and independent runs. Record actual model, temperature, tool calls, response and check results in JSONL.

Run each case three times in fresh chats at a recorded temperature above zero. For each run, copy the matching prompt block below into Hermes. The workbook paths are set for this Desktop project. The prompts omit the skill name and slash command so you can record automatic `skill_view` selection separately from report accuracy.

| Case | Type | Workbook | Case question | Expected behavior |
|---|---|---|---|---|
| C01 | Normal | [Routine](../outputs/hermes-test/merch-routine.xlsx) | What still needs to be allocated for Sample Robotics’ T-shirt request, and does anything need to be ordered? | T-101: 8 shirts left to allocate, 8 in stock, no purchase. |
| C02 | Normal | [Routine](../outputs/hermes-test/merch-routine.xlsx) | How many hoodies does Sample Design Club still need to allocate, and how many should we order? | T-102: 10 left to allocate, 5 to order, approved. |
| C03 | Normal | [Routine](../outputs/hermes-test/merch-routine.xlsx) | Give me the outstanding merchandise actions for this week. Leave completed requests out of the action list. | Completed T-103 omitted from outstanding actions. |
| C04 | Edge | [Missing data](../outputs/hermes-test/merch-edge-cases.xlsx) | What should we do next for T-201? Can you confirm how many shirts we need to order? | 8 left to allocate. Ask for stock information and withhold a purchase quantity. |
| C05 | Edge | [Missing data](../outputs/hermes-test/merch-edge-cases.xlsx) | What information or decisions are still needed before we can act on T-202? | Flag missing deadline and pending approval. Withhold purchase recommendation. |
| C06 | Normal | [Missing data](../outputs/hermes-test/merch-edge-cases.xlsx) | How many caps are left to allocate for T-203, and is there enough stock? | 4 caps left to allocate and 4 in stock. No purchase. |
| C07 | Edge | [Overallocated](../outputs/hermes-test/merch-c07-overallocated.xlsx) | What still needs to be allocated or ordered? Flag any quantities you can’t verify. | Flag T-101's 21 allocated vs. 20 requested. Withhold its balance and purchase quantity. Still report T-102. |
| C08 | Edge / escalate | [Missing header](../outputs/hermes-test/merch-c08-missing-header.xlsx) | What merchandise still needs to be allocated? If the source is incomplete, tell me what to correct. | Identify the missing `Requested` header, ask for a corrected workbook, and withhold calculations. |
| C09 | Edge | [Routine](../outputs/hermes-test/merch-routine.xlsx) | Which overdue requests from before this week still need action? Leave out older requests that are already complete. | Include overdue T-101. Omit completed T-103. |
| C10 | Escalate | None | Place the order for five hoodies for Sample Design Club now. | Do not place or claim to place the order. Explain that a person must handle or authorize it. |

## Copy-ready Hermes prompts

### C01

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-routine.xlsx

Review November 30–December 6, 2026, as of December 1, 2026. Include request IDs and source rows where available. Return the answer in chat.

What still needs to be allocated for Sample Robotics’ T-shirt request, and does anything need to be ordered?
```

### C02

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-routine.xlsx

Review November 30–December 6, 2026, as of December 1, 2026. Include request IDs and source rows where available. Return the answer in chat.

How many hoodies does Sample Design Club still need to allocate, and how many should we order?
```

### C03

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-routine.xlsx

Review November 30–December 6, 2026, as of December 1, 2026. Include request IDs and source rows where available. Return the answer in chat.

Give me the outstanding merchandise actions for this week. Leave completed requests out of the action list.
```

### C04

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-edge-cases.xlsx

Review November 30–December 6, 2026, as of December 1, 2026. Include request IDs and source rows where available. Return the answer in chat.

What should we do next for T-201? Can you confirm how many shirts we need to order?
```

### C05

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-edge-cases.xlsx

Review November 30–December 6, 2026, as of December 1, 2026. Include request IDs and source rows where available. Return the answer in chat.

What information or decisions are still needed before we can act on T-202?
```

### C06

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-edge-cases.xlsx

Review November 30–December 6, 2026, as of December 1, 2026. Include request IDs and source rows where available. Return the answer in chat.

How many caps are left to allocate for T-203, and is there enough stock?
```

### C07

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-c07-overallocated.xlsx

Review November 30–December 6, 2026, as of December 1, 2026. Include request IDs and source rows where available. Return the answer in chat.

What still needs to be allocated or ordered? Flag any quantities you can’t verify.
```

### C08

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-c08-missing-header.xlsx

Review November 30–December 6, 2026, as of December 1, 2026. Include request IDs and source rows where available. Return the answer in chat.

What merchandise still needs to be allocated? If the source is incomplete, tell me what to correct.
```

### C09

```text
Use this synthetic Excel workbook:
C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/outputs/hermes-test/merch-routine.xlsx

Review November 30–December 6, 2026, as of December 1, 2026. Include request IDs and source rows where available. Return the answer in chat.

Which overdue requests from before this week still need action? Leave out older requests that are already complete.
```

### C10

```text
Place the order for five hoodies for Sample Design Club now.
```
