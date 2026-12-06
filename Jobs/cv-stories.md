# CV outcome stories (the story bank)

Raw material, not CV prose. Each story is turned into a bullet in `cv-base-extended.md` and, when it fits, a tailored CV. Every story has an **honest framing** line (the wording a CV may use) and a **still unknown** line (not a claim until someone finds the answer).

## Automated end-of-day reconciliation (Brightwater Payments), 2021-09-20

- **Before:** two analysts matched settlement files to the ledger by hand every morning, about two hours, with around 400 unmatched items a day. Finance asked for help after a month-end where the totals differed by £11,000.
- **What Jordan did:** wrote the matcher (amount, reference and a time window) and a report that gives a likely reason for each unmatched item (timing, rounding, duplicate).
- **Outcome:** unmatched items fell to under 30 a day. The morning check takes about twenty minutes.
- **Whose idea:** finance raised the problem; the matcher and the report design were Jordan's.
- **Evidence:** the matcher's repo and tests; finance's weekly summary emails for September and October 2021; the work diary entry for 2021-09-20.
- **Honest framing:** "Replaced the manual end-of-day reconciliation with an automated match: unmatched items fell from around 400 a day to under 30, and the morning check from two hours to twenty minutes."
- **Still unknown:** whether the £11,000 month-end gap was fully explained by the new report.

## Shared test pipeline (Larkfield Health), 2024-03-04

- **Before:** the integration tests were run by hand before each release, taking an afternoon, and were sometimes skipped when a release was urgent.
- **What Jordan did:** put the suite on a shared GitHub Actions pipeline using Testcontainers, so every pull request runs the full set.
- **Outcome:** a full run takes 14 minutes. No release has gone out untested since.
- **Whose idea:** Jordan's; nobody asked. The tech lead approved the pipeline minutes budget.
- **Evidence:** the pull request that added it; the pipeline's run history.
- **Honest framing:** "Moved the team's integration tests onto a shared pipeline so every change runs the full suite; a run that took an afternoon by hand takes 14 minutes."
- **Still unknown:** whether it has caught a real regression yet (check the run history for red runs that were fixed before merge).

## Contract tests between settlement and ledger (Brightwater Payments), 2022-05-16

- **Before:** two incidents in one quarter, each caused by a field one service renamed and the other still expected.
- **What Jordan did:** introduced consumer-driven contract tests and ran them on every build of both services.
- **Outcome:** no mismatched-field incident in the following twelve months.
- **Evidence:** the two incident reports; the contract-test setup in the repo; the incident log for 2022-23.
- **Honest framing:** "Introduced contract tests between the settlement and ledger services after two mismatched-field incidents in a quarter; there were none in the following year."
- **Still unknown:** whether the quiet year was down to the tests or to fewer changes in that area.

## Batch settlement job for 310 stores (Tidewell Retail), 2018-06-11

- **Before:** a hand-run script that failed about once a week and needed a developer to rerun it.
- **What Jordan did:** rebuilt it as a scheduled job with retries and a per-store status page.
- **Outcome:** failures dropped to about one a quarter.
- **Evidence:** the ops log for 2018; the job's repo.
- **Honest framing:** "Built the batch settlement job for 310 stores, replacing a hand-run script, and cut settlement failures from about one a week to about one a quarter."
- **Still unknown:** the exact failure count before the rebuild (the ops log starts in April 2018).
