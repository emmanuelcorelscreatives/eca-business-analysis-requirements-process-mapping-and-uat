Business Analysis: Requirements, Process Mapping and UAT — Lesson 48: Guided build: Capstone analysis review
Resource: requirements.md
Purpose: State core rules with observable positive and negative acceptance boundaries.

# Requirements | analysis baseline 1.0

R1 | Owner: Intake | Source: S3 | Before routing, check required fields, service, and cost_center. Only CC-042 is permitted for this exercise. Reject an invalid or empty cost_center, identify that field, and do not route or activate. Acceptance: CC-042 can continue; CC-000 is REJECTED with routed=no and activated=no.
R2 | Owner: Service Owner | Source: S2 | A validated request requires Service Owner approval before activation. If approval is not true, leave the request PENDING_APPROVAL and do not activate. Acceptance: owner_approval=true can continue; false cannot activate. The local simulator reads an approval value; it does not authenticate the approver.
R3 | Owner: Fulfillment Analyst | Sources: S1, S2, S3 | For a valid request with owner_approval=true, return CLOSED with routed=yes and activated=yes in the sample flow. Acceptance: T1 and corrected T3 reach CLOSED; T2 never activates.
R4 | Owner: Business Analyst | Source: S4 | Each sample response displays request_id and disposition. Acceptance: the response for SR-104 identifies SR-104; both responses for SR-105 identify SR-105 and show their respective dispositions.

These requirements describe the proposed behavior; the simulator checks sample responses, not live provisioning.

Verified course plan date: 2026-11-04