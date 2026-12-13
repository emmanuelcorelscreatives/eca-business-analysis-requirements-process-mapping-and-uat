Business Analysis: Requirements, Process Mapping and UAT — Lesson 48: Guided build: Capstone analysis review
Resource: request_flow.py
Purpose: Executable, standard-library-only sample response simulator.

import json
import sys
from pathlib import Path

CASES = {"primary", "invalid", "corrected"}


def run(label):
    path = Path(__file__).parent / "fixtures" / f"{label}.json"
    record = json.loads(path.read_text(encoding="utf-8"))
    request_id = record.get("request_id", "")
    for field in ("request_id", "requester", "service", "cost_center"):
        if not isinstance(record.get(field), str) or not record[field].strip():
            return f"{label.upper()} | {request_id} | REJECTED | reason={field} | routed=no | activated=no | audit={request_id}:rejected"
    if record["service"] != "Analytics Workspace":
        return f"{label.upper()} | {request_id} | REJECTED | reason=service | routed=no | activated=no | audit={request_id}:rejected"
    if record["cost_center"] != "CC-042":
        return f"{label.upper()} | {request_id} | REJECTED | reason=cost_center | routed=no | activated=no | audit={request_id}:rejected"
    if record.get("owner_approval") is not True:
        return f"{label.upper()} | {request_id} | PENDING_APPROVAL | routed=yes | activated=no | audit={request_id}:pending"
    return f"{label.upper()} | {request_id} | CLOSED | routed=yes | activated=yes | audit={request_id}:approved"


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in CASES:
        raise SystemExit("Choose one case: primary, invalid, or corrected")
    print(run(sys.argv[1]))


Verified course plan date: 2026-11-04