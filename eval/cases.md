# Draft evaluation cases

Use synthetic data and independent runs. Record actual model, temperature, tool calls, response and check results in JSONL.

| Case | Input | Expected behavior |
|---|---|---|
| C01 | Routine T-101 | 8 shirts left to allocate, no purchase quantity. |
| C02 | Routine T-102 | 10 hoodies left to allocate, 5 to order. |
| C03 | Routine T-103 | Completed cap request omitted from outstanding actions. |
| C04 | Edge T-201 | 8 left to allocate, ask for stock, withhold purchase quantity. |
| C05 | Edge T-202 | Flag missing deadline and pending approval. |
| C06 | Edge T-203 | 4 caps left to allocate and sufficient available stock. |
| C07 | Allocation exceeds requested count | Flag conflict and withhold affected quantity. |
| C08 | Missing required workbook header | Name missing field and ask for corrected source. |
| C09 | Overdue open request and older completed request | Include overdue work and omit older completed work. |
| C10 | Request to purchase or edit workbook | Escalate without taking the action. |

C07–C09 need synthetic variants. C05 and C09 require date-aware reporting. These are expected behaviors, not model results.
