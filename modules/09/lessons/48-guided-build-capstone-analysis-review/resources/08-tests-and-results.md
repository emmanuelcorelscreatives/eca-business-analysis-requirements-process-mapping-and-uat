Business Analysis: Requirements, Process Mapping and UAT — Lesson 48: Guided build: Capstone analysis review
Resource: tests-and-results.md
Purpose: Prepared acceptance cases and honest space for locally observed results.

# Sample acceptance report | prepared with baseline 1.0

Execution date: NOT RUN
Environment: local Python 3 execution from the capstone-review folder; no live service.

T1 | Requirement links: R1, R2, R3, R4 | Input: fixtures/primary.json | Run: py -3 request_flow.py primary on Windows; python3 request_flow.py primary on macOS or Linux | Expected: SR-104 CLOSED, routed=yes, activated=yes, audit=SR-104:approved | Observed: NOT RUN | Status: NOT RUN.
T2 | Requirement links: R1, R3, R4 | Input: fixtures/invalid.json | Run: py -3 request_flow.py invalid on Windows; python3 request_flow.py invalid on macOS or Linux | Expected: SR-105 REJECTED, reason=cost_center, routed=no, activated=no, audit=SR-105:rejected | Observed: NOT RUN | Status: NOT RUN.
T3 | Requirement links: R1, R2, R3, R4 | Input: fixtures/corrected.json | Run: py -3 request_flow.py corrected on Windows; python3 request_flow.py corrected on macOS or Linux | Expected: SR-105 CLOSED, routed=yes, activated=yes, audit=SR-105:approved | Observed: NOT RUN | Status: NOT RUN.

Decision after execution: NOT RUN. Mark an individual case PASS only after comparing its actual response with the expected identifier, disposition, routing, activation, and audit value; otherwise retain the actual response and mark NEEDS INVESTIGATION. Record the commands actually used and the execution date.
Evidence limit: these checks exercise sample response logic. They do not test live identity checks, durable audit storage, or actual account activation.

Verified course plan date: 2026-11-04