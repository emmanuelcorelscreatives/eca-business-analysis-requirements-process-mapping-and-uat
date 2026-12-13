# UAT worksheet and worked review — baseline 1.1

Entry: check local Python, fixture filenames, and [the trace](MODEL.md). Execute on synthetic snapshots only. Use [the catalogue](acceptance-cases.json) for exact expected dictionaries, reasons and audit markers. Automated equality compares each observed dictionary to its declared expectation; separate subprocess checks compare the complete three CLI lines and exit status. Cases with invalid input can pass UAT when the app rejects them as expected.

| Test | Exercise input | Expected decision | Routed | Activated | Reason |
| --- | --- | --- | --- | --- | --- |
| T1 | SR-104, eligible, approved | CLOSED | yes | yes | absent |
| T2 | SR-105, CC-000, approved | REJECTED | no | no | cost_center |
| T3 | SR-105, CC-042, approved | CLOSED | yes | yes | absent |
| T4 | Eligible with Boolean `false` | PENDING_APPROVAL | yes | no | absent |
| T5–T9 | Blank requester, other service, empty cost center, empty ID, numeric requester | REJECTED | no | no | first offending field |
| T10–T13 | String `"true"`, integer `1`, null or missing approval | REJECTED | no | no | owner_approval |
| T14–T16 | Invalid cost center with false approval; invalid service and cost center; trailing space on service | REJECTED | no | no | cost_center; service; service, respectively |

## Record your observations

| Case / requirement | Build and command | Exact expected vs. observed output | PASS / FAIL / BLOCKED | Evidence / issue ID |
| --- | --- | --- | --- | --- |
| [fill] | [fill; include execution date and Python version] | [fill] | [fill] | [fill] |

If a field is wrong, retain the input and both values. Log a finding with case, requirement, reproduction command, expected and actual output, impact, owner, and proposed next action. For example, if `"true"` routes, T10 fails R1: send to the validation owner, keep T4 as a regression check, and rerun T10–T13 after fixing. If a fixture is missing, mark the run BLOCKED until setup is repaired; do not call the requirement failed without behavioral evidence.

## Worked answer and readiness recommendation

- `false` is valid data (R1), so P3 is reached, but P4 stops activation (R2); T4 is pending. `"true"` is invalid data, so T10 stops at P2 even though the text looks like approval. Neither may activate (R3).
- For T2, R1 evaluates cost center before approval, so eligibility failure cannot be overridden by Boolean `true`. Changing only `cost_center` produces T3; both outputs retain SR-105 (R4), and the original rejection remains visible.
- If all stated checks pass, the **sample logic** is ready for an offline walkthrough. The exercise does not establish stakeholder sign-off or prove access controls, approval identity, audit storage, or external activation. Those need independent evidence; do not recommend live release from this pack alone.
