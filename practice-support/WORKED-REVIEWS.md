# Worked reviews — compare only after an attempt

These are document-level model answers, not new stakeholder replies or executed service results. The original lesson materials provide most worked examples; the [audit route](LESSON-AUDIT.md) points to those rather than duplicating them.

## Lesson 2

Supported problem: email requests sometimes lack details needed to begin work, leading to repeat requests for information; requesters also ask for progress while awaiting assignment. Desired outcome: fewer avoidable exchanges and clearer progress information, without presupposing a portal. A defensible proposed boundary is receipt through assignment and status visibility; mark that as your draft boundary, not a supplied approval. Purchase/build and wider service redesign are excluded from this draft. No measured rate, cost saving or cause is supplied.

## Lesson 3

| Party | Supported classification | Exact authority or limit |
| --- | --- | --- |
| Requesters | User | Submit and check status; no change approval stated |
| Service agents | User | Enter, route and update requests; no change approval stated |
| Service operations manager | Owner, approver | Accountable for service process; approves workflow changes |
| Compliance officer | Approver | Access and retention rules, not the whole release |
| Operations director | Approver | Release budget and go-live decision |
| IT support team | Affected party | Updates support instructions; explicitly not service-policy approver |
| Finance lead | User of the monthly report | Receives the report; no process ownership or approval stated |

If you use a narrower definition of “User” excluding report consumers, record Finance as affected and state the definition; do not infer authority. Multi-label mapping requires a separate supporting action for each label. Lesson 3's saved narration explains classification but does not complete example rows; this table closes the material practice gap, not a claim that the narrated demo now does so.

## Lesson 8

SR-101 E01–E06: complete approved path to fulfillment and completion notice. SR-102 E07–E14: desk requests missing delivery address → requester replies → desk checks → owner approves → fulfillment → notice. SR-103 E15–E22: security review returns to desk for owner confirmation → desk asks owner → owner rejects → desk closes → portal notifies. SR-104 E23–E31: approval first, requester then asks desk to cancel, desk forwards cancellation to Fulfilment, Fulfilment confirms **no access was granted**, desk closes cancelled and portal notifies. Do not redraw E27 as a fulfillment action or treat approval as proof access was granted.

## Lesson 19

Equipment case R3: incomplete → employee corrects asset ID → recheck; complete ordinary → technician scheduling; complete urgent-safety → safety officer → cleared: technician scheduling, not cleared: employee with reason. R4's every-repair director gate and refusal closure are unsupported: omit them from the reviewed candidate while preserving the suggested draft. Every changed R2 step needs a reference: form requirement replaces email asset follow-up (R1/R3); urgent safety and both outcomes remain (R2/R3); R4 is not an agreed rule. A separate authorization policy, if any, remains an owner question, not a new approval.

## Lesson 25

Keep the priorities and unaffected fields. REQ-201: owner Digital Service Owner; at least 95% of successful submissions display reference within 5 seconds **after acceptance**; source E-201. No resolution target is added. REQ-202: owner Service Operations Manager; for 100% of attempts with neither email nor telephone, display **Enter an email address or telephone number**, create no record; rationale already supported, source E-202. Do not misread “no email address or telephone number” as rejecting an otherwise valid single contact route. REQ-203: keep Digital Service Owner, Should, and existing 98%/2-minute acceptance; add rationale **Give requesters evidence that their cancellation was completed**, source E-203. Mark ready for review only after all required fields have supported wording; this is not a service performance pass.

## Lesson 27

| Supplied record | Expected specification outcome |
| --- | --- |
| Active, Standard, effort 8, locations 1 | Eligible, 2.5 hours |
| Active, Standard, effort 8, locations 6 | Eligible, capped at 4 hours |
| Active, Standard, effort 9, locations 1 | Valid but not eligible; no allowance |
| Inactive, Standard, effort 8, locations 1 | Valid but not eligible; no allowance |
| Active, Standard, effort 8, locations 0 | Needs correction: locations; no decision or allowance |
| Blank status, Standard, effort 9, locations 7 | Needs correction: **status and locations**, not effort (9 is valid input even though ineligible) |

Validation is not the same as eligibility. Do not silently cap invalid locations 7 into 6 or issue an allowance for invalid records.

## Lesson 28

The November 4, 2026 date is the fictional case's fixed validation date, not today's changing clock or a universal business policy. Keep success acknowledgement separate from work completion. QUEUE_UNAVAILABLE follows an already-created Submitted request: retry the downstream queue handoff, not creation of a duplicate request; no retry schedule, idempotency implementation or live delivery guarantee is supplied.

## Lesson 31

One acceptable **proposed** wording: only Low, Normal, High are accepted; reject the entire update for Urgent and keep stored priority Normal. Proposed response: INVALID_PRIORITY, field priority, message “Priority must be Low, Normal, or High.” A separate positive trial Normal → High expects confirmation and stored High. The exact new error code/message are your proposed design, not supplied approved responses. Both observed-result cells remain empty without an implementation. Original omission and rejected fixture remain visible.

## Lesson 39

The literal valid summary “Request access to inventory dashboard” is 37 characters; “Help” is 4 and below the minimum 10. “No longer needed” is 16 and within cancellation reason 5–100. TC-03 creates its own request: do not depend on TC-01 having run. APPROVED-01 is a described fixture, not an actual included service record. The four supplied cases are specifications; a paper check may verify setup logic and expected values but not service execution.

## Lesson 41

Use the [complete narrated example](../modules/08/lessons/41-acceptance-decision/practice/INPUT-AND-REVIEW.md). Counts reconcile to five run, four passed and one failed **as supplied scenario entries**. Decision Pending; no sign-off. Queue checks do not pass the missing-notification requirement.

## Lesson 43

UAT-I-006 links UAT-07 → REQ-F-017/AC-2 → baseline 1.4. High urgency and Department blocked satisfy both conditions. Standard Operations/Request submitted differs from Urgent Operations/Sent for urgent review, supporting the **scenario** defect classification, not a claim that we executed build 2.6.0-rc3. EV-UAT-07-R2.png is a cited fictional reference; no such screenshot is supplied. Keep IND-UAT-07-01 Assigned with observations/evidence empty. Do not fabricate the independent participant's result or a technical root cause.

## Lesson 49

Use supplied decision D-01, not a new decision: costs **below $500** → service queue without approval; **$500 and above** → manager approval before queue; approval → queued, denial → Rejected. At $499, $500 and $501 the expected initial outcomes are respectively Queued, Pending manager approval, Pending manager approval. Add T-10's post-approval assertion and a denial check if extending coverage. T-01/T-02 remain regressions. These are written and locally evaluated fixture expectations, not an independent handover review or application run.
