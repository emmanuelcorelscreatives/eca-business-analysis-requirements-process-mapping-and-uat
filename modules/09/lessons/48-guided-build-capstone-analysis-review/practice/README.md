# Analytics Workspace access request — runnable capstone, baseline 1.1

Read the [supplied scenario facts S1–S5](../resources/02-source-brief.md) and [change brief](../resources/03-change-brief.md) first. Use this runnable baseline in place of the older prepared-only implementation and manifest. The supplied downloads remain as reference for baseline 1.0; the wrapped `.py` and `.json` downloads are not the runnable files. Lesson 42's browser simulator and Lesson 49's cost-threshold challenge use separate rules; do not copy their manager-approval criteria into this case.

## Setup and execution

Open a terminal in this `practice` folder. Python 3.8+ is enough; no packages, network, credentials, or live accounts are needed. On Windows replace `python3` with `py -3`.

```text
python3 -B request_flow.py primary
python3 -B request_flow.py invalid
python3 -B request_flow.py corrected
python3 -B -m unittest -v
```

Compare all output fields with [the case catalogue](acceptance-cases.json) and the [execution worksheet](UAT.md). Expected results are a comparison baseline, not a record of what you actually observed. Keep both SR-105 fixtures; they are two separate snapshots, not two writes to a real system. `routed=yes` and `activated=yes` are modeled flags; no external action happens.

## Guided build and submission

1. Draw the starting and proposed flows from [the process and trace model](MODEL.md), including the correction loop. Mark who owns each handoff.
2. Before running the tests, predict how Boolean `false`, the string `"true"`, and `CC-000` plus Boolean `true` will differ. State where each stops and why.
3. Run the three sample commands and all automated tests. In a separate worksheet record your own date, Python version, command, input, exact observed fields, PASS/FAIL/BLOCKED, and requirement ID. Write a finding for any mismatch; do not edit the expected result to match an incorrect observation.
4. Check your reasoning against the worked answer in [the UAT worksheet](UAT.md). Submit the process map, requirement-to-test trace, original and corrected inputs, execution record, and readiness recommendation (with evidence limitations).
