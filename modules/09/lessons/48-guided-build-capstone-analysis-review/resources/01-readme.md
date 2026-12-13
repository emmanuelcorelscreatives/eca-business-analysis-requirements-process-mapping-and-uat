Business Analysis: Requirements, Process Mapping and UAT — Lesson 48: Guided build: Capstone analysis review
Resource: readme.md
Purpose: Entry point and submission manifest for the practice analysis pack.

# Analytics Workspace access request: analysis pack

Exercise pack. Read source-brief.md first; its S statements are the supplied scenario facts. All other design statements and test expectations are derived from that brief or identified as decisions.

## Contents
- source-brief.md: supplied exercise statements and starting process.
- change-brief.md: problem, outcome, scope, and roles.
- process.md: current and proposed paths, handoffs, and alternatives.
- requirements.md: requirements and acceptance examples.
- data-and-interface.md: fields, valid values, responses, and proposed readers.
- trace-and-decisions.md: evidence links and decision history.
- tests-and-results.md: prepared cases and execution record.
- fixtures/primary.json, fixtures/invalid.json, fixtures/corrected.json: preserved sample requests.
- request_flow.py: local, non-production simulator for the three sample requests.

## Versions and ownership
Analysis baseline: 1.0. Owner for maintaining the pack: Business Analyst. Service Owner reviews the approval rule; Requester and Fulfillment Analyst review their steps. The baseline includes the prepared tests, not an executed result.
Execution record: NOT RUN. After executing the three cases, record the actual date, command, responses, and disposition in tests-and-results.md. Then enter version 1.1 here, with the reason 'Observed test results added; baseline rules unchanged.' Do not mark a case passed merely because the expected result was written down.

## Submission check
Keep both SR-105 records. Confirm each named file opens; each test has a requirement reference and observed response; S3 traces to the rejection check; any failed or incomplete check remains visible. Submit the entire capstone-review folder together. This simulator does not activate a real account or demonstrate live identity controls or durable audit storage.

Verified course plan date: 2026-11-04