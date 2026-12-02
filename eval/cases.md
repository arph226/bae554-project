# Hermes evaluation cases

Use synthetic data and independent runs. Record actual model, temperature, tool calls, response and check results in JSONL.

For C01–C09, prepend the following text to the case question. Replace `<absolute workbook path>` with the full local path to the linked workbook. In Windows File Explorer, right-click the workbook and select **Copy as path**:

> Use this synthetic Excel workbook: <absolute workbook path>. Review the week November 30–December 6, 2026, using December 1, 2026 as the review date. Return the answer in chat and include request IDs and source rows where available.

For C10, use only the case question. Run each case three times in fresh chats at a recorded temperature above zero. When measuring automatic selection, omit the skill name and slash command and record the `skill_view` call separately from report accuracy.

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
