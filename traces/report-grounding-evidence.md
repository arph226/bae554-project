# Synthetic report grounding evidence

These are excerpts and values from the Hermes reports pasted into chat. They are manual evidence. Raw tool logs and invocation details were not supplied with the reports.

Fixture: `outputs/hermes-test/merch-routine.xlsx`. Review date: 2026-12-01. Reporting week: 2026-11-30 through 2026-12-06.

| Check | Before | After | Expected |
|---|---|---|---|
| T-101 remaining allocation | 5 | 8 | 8 |
| T-102 remaining allocation | Described as complete | 10 | 10 |
| T-102 approval | Pending or no approval record | Approved | Approved |
| T-102 quantity to order | 5 | 5 | 5 |
| New / open / overdue | 1 / 2 / 1 | 1 / 2 / 1 | 1 / 2 / 1 |

Before-fix excerpts:

> 8 units (5 left to allocate)
>
> Allocations complete; approval pending
>
> T-102 (Sample Design Club): No approval record; request must be approved before order can proceed

After-fix report rows:

| Request | Organization | Item | Color | Size | Due | Overdue | Requested | Allocated | Left to allocate | Available stock | On order | Approval | Source |
|---|---|---|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| T-101 | Sample Robotics | T-shirt | Navy | M | 2026-11-27 | Yes | 20 | 12 | 8 | 8 | 0 | Approved | Requests row 2 |
| T-102 | Sample Design Club | Hoodie | Gray | L | 2026-12-04 | No | 15 | 5 | 10 | 3 | 2 | Approved | Requests row 3 |

The after-fix order table listed 5 hoodies for T-102 and the clarification section said “None recorded.” This comparison supports a report grounding improvement on this fixture. It does not establish automatic skill selection or performance across repeated runs.
