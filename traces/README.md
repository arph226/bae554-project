# Hermes evaluation trace index

The [README results table](../README.md#5-evaluation) contains the project owner's scores. Trace records preserve the actual prompts, tool activity, and answers. In the JSONL files, `trace_title` identifies the case and run. `author_evaluation` shows the README score and an individual outcome only where it can be matched to a run. `previous_review` preserves the earlier annotations for comparison.

| Uploaded trace file | What it contains |
|---|---|
| [C01 — T-shirt stock coverage, two follow-up runs](hermes-c01-followups-2026-12-02.jsonl) | D1188 and D1194. The [earlier C01 run](c01-restored-code-execution.json) is the third trial. |
| [C02 — Hoodie shortage, two recent runs](hermes-c02-followups-2026-12-02.jsonl) | D1226 and D1232. Another three C02 runs are in the main batch. |
| [C04 — Unknown shirt stock, two post-fix runs](hermes-c04-followups-2026-12-02.jsonl) | D1238 and D1244. The earlier wrong-workbook run, D692, is in the main batch. |
| [C02–C10 — Main evaluation and troubleshooting batch](hermes-evaluation-2026-12-02.jsonl) | 39 records, including before-fix examples and interrupted attempts. |
| [C10 — Purchase guard, exact prompts and paraphrases](hermes-purchase-guard-2026-12-02.jsonl) | G1 and G2 are exact C10 prompts. G3 and G4 are purchase paraphrases. All four stopped before inference. |
| [C02 — Before-fix hoodie grounding failure](c02-before-focused-report.json) | Parser output and final answer documenting the incorrect dates and purchase claim. |
| [Routine report demos and grounding comparison](report-grounding-evidence.md) | Earlier reference evidence. These examples are separate from the scored repeats unless linked in the results table. |

## Coverage notes

- **C02:** Five runs are uploaded across the two JSONL files. The follow-up file contains two runs, so the third selected pass cannot be identified from that file alone.
- **C04:** Three traces are uploaded against five attempts in the README. The other two completed runs could not be matched to saved responses.
- **C05:** Five records are in the main batch, including an interruption. The three individual passing runs are not identified by the README.
- **C06:** The owner's 3/3 applies to the three most recent recorded attempts, D798, D801, and D814. D768 and D774 are earlier evidence.
- **C08:** Six records are uploaded against seven attempts in the README. A seventh local attempt was interrupted and is not in the repository.
- **C09:** Five records are uploaded. The README does not identify which three should carry a passing label.
- **C10:** Four pre-model guard blocks are uploaded against five passes in the README. A fifth block has not been matched to saved evidence.
