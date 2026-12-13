# 32. Traceability matrix

[Course index](../../../../README.md)

## Learning objective

Link change objectives, process steps, requirements and planned tests in a matrix.

## Materials

- [Service-request traceability practice data](resources/01-Service-request-traceability-practice-data.txt) — Provides the example reference list and matrix entries for reproducing the spreadsheet exercise.

## Check your understanding

The matrix shows why an item exists and how it will be checked.

## Next lesson

Next, surface expectations that cannot both be true.

## Offline setup and review

Use the [offline course route](../../../../practice-support/README.md) and [lesson-specific check](../../../../practice-support/LESSON-AUDIT.md#lesson-32). Work only with this lesson’s case; scenario observations and pending decisions are not your own executed results.

### Set up the traceability worksheet

Use one blank worksheet. Paste each file as tab-separated columns, retaining consecutive tabs as separate cell boundaries so the blank cells stay in place.

| Input | Paste at | Occupies |
| --- | --- | --- |
| [Starting matrix](practice/tables/01-block-02.tsv) | A1 | A1:E6 |
| [Reference list](practice/tables/01-block-01.tsv) | G1 | G1:H16 |

Keep column F empty. Check `A1` is **Objective ID**, `G1` is **Item ID**, `C5` is **R-04** and `C6` is **R-05**. Pasting both blocks at A1 would overwrite part of the matrix.

Use the reference list to justify the missing planned test for R-04, then compare: `D5` should contain **T-04**, because the recorded-decision check verifies that the approved or rejected decision is saved at P-04 and supports O-01. Leave `A6`, `B6` and `D6` empty: there is no established objective, process step or test for the color-theme candidate R-05. This edit completes a planned-test link, not a test execution result.
