# Process, requirements, data and trace — baseline 1.1

**O1:** control Analytics Workspace access and make the result visible (S1–S4). **S5** describes the starting point, not a measured failure rate: C1 Requester emails Intake → C2 Intake hands request to Service Owner → C3 Service Owner returns a decision → C4 Fulfillment receives approved requests. The supplied description does not specify a structured validation outcome.

## Proposed process

| Step | Role and activity | Next step |
| --- | --- | --- |
| P1 | Requester submits or corrects request details | P2 |
| P2 | Intake checks the minimum data and eligibility | First invalid field → `REJECTED` via P6, without routing or activation; a separate corrected snapshot may restart at P1. Valid → P3. |
| P3 | Intake routes eligible request to the Service Owner | P4 |
| P4 | Service Owner approval is checked | No approval in this snapshot → `PENDING_APPROVAL` via P6, without activation. Approval → P5. |
| P5 | Fulfillment Analyst performs the modeled activation | P6 with `CLOSED` |
| P6 | Display disposition and request identifier | End of this evaluation |

The input is a **test snapshot** of a proposed workflow, not an actual submitted approval credential. The Boolean models evidence from the Service Owner; the requester is not given authority to self-approve. Having no approval (`false`) is distinct from a missing or malformed field. Explicit denial and reapproval workflows are outside this model; do not infer them from `false`.

## Data and interface

`request_id`, `requester`, `service`, and `cost_center` must be nonblank strings. Test whitespace for blankness without changing supplied nonblank values. Compare service (`Analytics Workspace`) and cost center (`CC-042`) exactly. `owner_approval` must be a JSON Boolean. Validate text fields in the order listed, then exact service, exact cost center, then Boolean type. Report the first failing field. An invalid or absent identifier is represented by an empty value, never a manufactured ID. Non-object input is a setup/input-shape error for this local model, not an evaluated request.

A response has `request_id`, `disposition`, `routed`, `activated`, and `audit`; a rejected response adds `reason` (the field name). `audit` is a printed marker only. Proposed data access remains as in the [original data and interface notes](../resources/06-data-and-interface.md); access control is not enforced by this simulator.

## Trace and acceptance gates

| Source → goal | Requirement and proposed owner | Process | Expected observable gate | Verified case IDs |
| --- | --- | --- | --- | --- |
| S3 → O1; D4 clarifies sample schema | **R1 — Intake:** validate input and eligibility before routing | P2 | Reject invalid or missing values with `reason`; neither route nor activate. CC-042 is eligible if other data is valid. | T1–T3, T5–T16 |
| S2 → O1 | **R2 — Service Owner:** only Boolean `true` is approval | P3, P4 | Valid `false` routes but remains pending. Invalid approval data fails R1 before this step. | T1, T3, T4 |
| S1, S2, S3 → O1 | **R3 — Fulfillment Analyst:** activate only after both gates succeed | P2–P6 | `CLOSED`, routed and activated, only for eligible approved samples. Other branches do not activate. | T1–T16 |
| S4 → O1; D4 clarifies missing ID | **R4 — Business Analyst:** expose ID and disposition | P6 including rejection and pending exits | Echo supplied valid ID; show an empty ID when invalid or absent. Show disposition in all evaluated paths. | T1–T16 |
| S5 → process evidence | Baseline context; not an automated simulator requirement | C1–C4 | Confirm the starting email handoff against the source brief by review. | Document review |

**Decisions:** D1 (S3) sets CC-042; do not widen eligibility. D2 retains the rejected SR-105 and evaluates the corrected snapshot separately. D3 excludes real provisioning, approver authentication, account permissions, and durable audit. **D4 (1.1, exercise clarification):** make already-declared field types explicit acceptance checks, treat malformed approval data as pre-routing validation failure, and show empty ID if there is no valid ID. This is a local exercise decision derived from the [supplied schema](../resources/06-data-and-interface.md), not a new stakeholder statement or deployment authorization. The approved, rejected and corrected reference inputs and expected outputs are unchanged.
