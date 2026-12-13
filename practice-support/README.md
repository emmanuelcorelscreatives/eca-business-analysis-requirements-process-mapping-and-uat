# Offline course route and evidence boundaries

Use the [lesson-by-lesson review](LESSON-AUDIT.md) alongside the course index. All 49 lessons were reviewed as separate fictional teaching cases. They reuse the **skill sequence**, not one global database or policy. Do not combine an urgent-routing rule, status set, approver role, or cancellation cutoff from one case with another simply because IDs repeat. The [worked reviews](WORKED-REVIEWS.md) fill explicit practice gaps without deciding open policy questions.

## Setup, inputs and outputs

- No customer data, credentials, paid account, or live service is needed. A text editor and paper are sufficient for document/map exercises; an **already installed** local spreadsheet or drawing tool can replace the demonstrated hosted tools. Do not visit the external links just to complete these exercises. Web-interface menu names are illustrative, not a prerequisite for the offline route.
- Keep a local working folder per lesson, e.g. `work/lesson-08/`. Originals in `resources/` are reference inputs. Start blank answers in your working folder, then compare with the completed examples. Keep faulty drafts and source event records unchanged; label your correction as a new candidate, not approved.
- [Indexed source-exact tables](TABLE-INDEX.md) in `practice/tables/*.tsv` companions remove headers and prose from copyable tables. Use the destination cells and tab names specified by each lesson; A1 is the usual starting point, not a rule for all blocks. In [Lesson 32](../modules/07/lessons/32-traceability-matrix/README.md#set-up-the-traceability-worksheet), paste the matrix at A1 and reference list at G1 on the same sheet. Select tab separators and keep empty fields. Lesson 24 intentionally combines two-column metadata with a nine-column catalogue; its metadata occupies the first three rows, and the catalogue starts on row 4. Do not treat metadata as catalogue rows. Preserve empty cells. Lesson 30's Observed cells stay empty until an application is actually executed; this course supplies a specification, not the application for that case.
- The download wrappers (`Business Analysis…`, Resource, Purpose, Verified date) are not Python, JSON, Mermaid or HTML source. Use the clean companion where provided. When constructing a document or table, copy only its marked section. Mermaid files for lessons 12 and 18 can be read as text offline or opened in an already available renderer; use the code body, not the wrapper. Do not claim rendered usability from a text-only trace check.
- Lesson 16 now has the missing case input and starter route. Lesson 23 has its narrated pilot facts; Lesson 25 has the literal workbook tables and a local-sheet route; Lesson 41 has the narrated sample decision inputs; Lesson 42 has the actual local HTML and blank report; Lesson 47 has the actual folder pack described by the source. These additions do not invent a production application.
- Lesson 39 writes cases; no login, `APPROVED-01` account, or service exists here. Use the fixture description on paper. Likewise Lesson 43's build `2.6.0-rc3` and `EV-UAT-07-R2.png` are **scenario references**, not a delivered app or screenshot. Do a document comparison; keep independent execution pending, not “passed.”
- [Lesson 48](../modules/09/lessons/48-guided-build-capstone-analysis-review/practice/README.md) remains the separately verified Python capstone. Its original successful run is not repeated by the whole-course checks below. Use lowercase `invalid.json` and `corrected.json` as committed; the saved narration sometimes capitalizes those names. The repaired pack labels its design clarification baseline 1.1, whereas the original narration uses 1.1 for adding observed results only. Keep these two revision reasons distinct in your submission: record the exact committed model revision, then date your own execution separately. Do not relabel the old run or silently merge version meanings.

## Actual local checks

From repo root, with Python 3.8+ and Node.js 18+ **already installed**:

```text
python3 -B practice-support/check_materials.py
node practice-support/check-uat42.cjs
```

On Windows replace `python3` by `py -3`. No install, package manager, network, server or service is involved. These checks read source tables, compare calculations, preserve blanks, and execute Lesson 42's unchanged JavaScript with a tiny test DOM. Results distinguish **harness checks** from **business UAT**: Lesson 42 should still demonstrate 2 passing cases and 1 failing urgent-approval case. It is intentionally not repaired to three passes. The Python capstone tests are not imported or invoked here.

## Submission and empirical gates

For every lesson retain source IDs, your draft, the compared expected result, actual observation or explicit NOT RUN, and limitations. Group the eight stage deliverables under their own case name; for an integrated submission select one consistent baseline, such as Lesson 48, not an undocumented merge of cases. Use the Lesson 47 version/recovery pattern for your handover.

Offline source/calculation checks do not establish actual spreadsheet recalculation/import UI, map layout/readability, browser interaction/printing/accessibility, independent learner execution, real identity/access/audit behavior, stakeholder acceptance, or published download availability. No referenced real approval is implied. Those remain empirical gates if such claims are needed. When a rule is unresolved (e.g. Lesson 22 spaces-only summary; Lesson 33 closure; Lesson 45 urgent authority), the correct result is a question and a named owner, not a fabricated expected behavior.
