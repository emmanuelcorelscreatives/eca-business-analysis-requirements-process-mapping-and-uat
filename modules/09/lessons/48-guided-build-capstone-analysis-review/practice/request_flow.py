"""Offline response model, not provisioning, authentication or persistent audit."""
import json
import sys
from pathlib import Path

CASES = {"primary", "invalid", "corrected"}


def evaluate(record):
    """Validate before routing. A Boolean false is pending, not an invalid field."""
    if not isinstance(record, dict):
        raise ValueError("A request must be a JSON object")
    request_id = record.get("request_id", "")
    if not isinstance(request_id, str) or not request_id.strip():
        request_id = ""
    result = {"request_id": request_id, "disposition": "REJECTED",
              "routed": "no", "activated": "no", "audit": f"{request_id}:rejected"}
    for field in ("request_id", "requester", "service", "cost_center"):
        if not isinstance(record.get(field), str) or not record[field].strip():
            return dict(result, reason=field)
    for field, value in (("service", "Analytics Workspace"), ("cost_center", "CC-042")):
        if record[field] != value:
            return dict(result, reason=field)
    # bool is an int subclass: isinstance(value, int) or truthiness is not a Boolean check.
    if type(record.get("owner_approval")) is not bool:
        return dict(result, reason="owner_approval")
    if not record["owner_approval"]:
        return dict(result, disposition="PENDING_APPROVAL", routed="yes",
                    audit=f"{request_id}:pending")
    return dict(result, disposition="CLOSED", routed="yes", activated="yes",
                audit=f"{request_id}:approved")


def run(label):
    if label not in CASES:
        raise ValueError("Unknown fixture")
    record = json.loads((Path(__file__).parent / "fixtures" / f"{label}.json").read_text(encoding="utf-8"))
    r = evaluate(record)
    fields = [label.upper(), r["request_id"], r["disposition"]]
    if "reason" in r:
        fields.append(f"reason={r['reason']}")
    fields.extend(f"{key}={r[key]}" for key in ("routed", "activated", "audit"))
    return " | ".join(fields)


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in CASES:
        raise SystemExit("Choose one case: primary, invalid, or corrected")
    print(run(sys.argv[1]))
