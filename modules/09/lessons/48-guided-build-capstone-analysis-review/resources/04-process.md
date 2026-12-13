Business Analysis: Requirements, Process Mapping and UAT — Lesson 48: Guided build: Capstone analysis review
Resource: process.md
Purpose: Connect current and proposed flows, roles, and exception paths.

# Process | analysis baseline 1.0

## Starting flow from S5
C1 Requester emails request to Intake -> C2 Intake hands request to Service Owner -> C3 Service Owner returns decision -> C4 Fulfillment receives the approved request. The supplied starting description does not define a structured cost-center validation result.

## Proposed primary path
P1 Requester submits request_id, requester, service, cost_center, and owner_approval evidence -> P2 Intake validates required fields, service, and cost_center -> P3 Intake routes an eligible request to the Service Owner -> P4 Service Owner approval is checked -> P5 Fulfillment Analyst activates access -> P6 outcome is CLOSED with request identifier and disposition. Sources: S1-S4.

## Alternative paths
At P2, missing or invalid fields -> REJECTED with the offending field; do not route; do not activate. A requester may correct the data and submit it for a fresh validation check. Source: S3.
At P4, owner_approval is not true -> PENDING_APPROVAL; do not activate or close as fulfilled. Source: S2.

Handoffs: Requester to Intake at P1; Intake to Service Owner after P2; Service Owner to Fulfillment after P4. These role assignments form the proposed design.

Verified course plan date: 2026-11-04