Business Analysis: Requirements, Process Mapping and UAT — Lesson 48: Guided build: Capstone analysis review
Resource: data-and-interface.md
Purpose: Define sample record fields, validations, proposed readers, and visible responses.

# Data rules and interface | analysis baseline 1.0

Input: request_id (required text; non-empty); requester (required text; non-empty); service (required text; for this sample, Analytics Workspace); cost_center (required text; permitted value CC-042); owner_approval (required Boolean: true or false). The exercise fixtures use made-up identifiers and requester names.
Validation order: reject a missing or empty required text field; reject a service other than Analytics Workspace; reject a cost_center other than CC-042; then check owner_approval. No invalid record advances to approval or activation.
Sample response fields: case label, request_id, disposition, routed, activated, audit. For invalid cost_center, also return reason=cost_center. For no approval, disposition=PENDING_APPROVAL, routed=yes, activated=no.
Proposed readers of a request record: Requester sees their own request and outcome; Intake sees fields needed for validation; Service Owner sees eligible requests for approval; Fulfillment Analyst sees approved requests needed for activation. This access design is not enforced by the local simulator.
The printed audit value is a sample response field, not evidence of durable audit storage.

Verified course plan date: 2026-11-04