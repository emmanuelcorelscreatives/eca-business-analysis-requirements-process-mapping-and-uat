Business Analysis: Requirements, Process Mapping and UAT — Lesson 48: Guided build: Capstone analysis review
Resource: change-brief.md
Purpose: Bound the example change and assign its process roles.

# Change brief | analysis baseline 1.0

Problem: The starting email handoff in S5 has no shared, structured request record showing validation and approval for the next role.
Desired outcome: An Analytics Workspace request is checked for the permitted cost center, sent to the Service Owner only if eligible, and given an outcome that shows whether fulfillment may activate access. Sources: S1-S4.
In scope: request fields, validation, approval handoff, fulfillment decision, displayed outcome, and sample acceptance checks.
Out of scope: connection to an identity platform, live account creation, and production audit storage.
Roles: Requester supplies or corrects request data. Intake validates and routes eligible requests. Service Owner decides approval. Fulfillment Analyst activates access only after validation and approval. Business Analyst maintains the analysis pack.
Success boundary: A valid, approved sample follows the primary path; an invalid cost center stops before approval or activation; a corrected sample is checked afresh.

Verified course plan date: 2026-11-04