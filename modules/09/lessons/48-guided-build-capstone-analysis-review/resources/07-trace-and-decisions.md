Business Analysis: Requirements, Process Mapping and UAT — Lesson 48: Guided build: Capstone analysis review
Resource: trace-and-decisions.md
Purpose: Provide source-to-test links and the rationale for the sample correction.

# Trace and decisions | analysis baseline 1.0

Objective O1: controlled Analytics Workspace access request (S1-S4).
S1 -> O1 -> P1, P5, P6 -> R3 -> T1, T3.
S2 -> O1 -> P3, P4, P5 -> R2, R3 -> T1, T3.
S3 -> O1 -> P2 and its rejection branch -> R1, R3 -> T1, T2, T3.
S4 -> O1 -> P6 and rejection outcome -> R4 -> T1, T2, T3.
S5 -> starting flow C1-C4 -> change problem and proposed handoffs.

Decision D1 | Analysis baseline 1.0 | Authority: supplied exercise brief S3 | CC-042 is the permitted exercise value; do not infer that other cost centers are allowed.
Decision D2 | Analysis baseline 1.0 | Authority: proposed correction path consistent with S3 | Preserve the rejected SR-105 record. Change its cost_center in a separate corrected record and repeat validation; do not change R1 to make CC-000 acceptable.
Decision D3 | Analysis baseline 1.0 | Authority: scope boundary in change-brief.md | The local simulator demonstrates response logic only; live activation, approver authentication, and persistent audit require separate integration evidence.

Verified course plan date: 2026-11-04