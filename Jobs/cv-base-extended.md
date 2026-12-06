# CV - Jordan Ellis (Extended)

**Source:** `Jobs/cv-base.md` + `Jobs/cv-stories.md`
**Contact:** jordan.ellis@example.com | +44 7700 900123 | [linkedin.com/in/jordan-ellis-example](https://www.linkedin.com/in/jordan-ellis-example/)
**Note:** For recruiters and hiring managers who ask for evidence of how Jordan works. Check contact details against `Jobs/candidate.md`.

> The technical-depth version: the base CV with each outcome story folded in. Any `[EXPAND]` marker has no evidence yet and must not go into anything sent.

---

## Professional Summary

Backend engineer with nine years in payments and healthcare software, mostly on the money-moving side: settlement, reconciliation and the pipelines that keep them honest. Test-first, small services, and a habit of writing the reason down next to the change.

---

## Larkfield Health, Senior Backend Engineer (2023 - present)

### Billing service (replacing the nightly export)
- **Before:** invoices came from a spreadsheet that the finance team exported at night and fixed by hand each morning.
- **What was done:** designed and built a service that creates invoices from appointment events, with a daily reconciliation report finance can read without help.
- **Outcome:** invoices appear within a minute of an appointment closing; the morning fix-up is gone.
- **Evidence:** release notes for the v1 cutover; finance's sign-off thread.
- [EXPAND] How many invoices a month go through it now.

### Shared test pipeline
- **Before:** the integration tests were run by hand before a release, which took an afternoon.
- **What was done:** put the suite on a shared GitHub Actions pipeline using Testcontainers, so every change runs the full set.
- **Outcome:** a full run takes 14 minutes; the afternoon of manual testing is gone.
- **Evidence:** the pipeline's run history; the pull request that added it.

---

## Brightwater Payments, Backend Engineer (2019 - 2023)

### Automated end-of-day reconciliation
- **Before:** two analysts matched settlement files to the ledger by hand each morning, about two hours, with around 400 unmatched items a day.
- **What was done:** wrote the matcher (amount, reference and a time window), plus a report that explains each unmatched item.
- **Outcome:** unmatched items fell to under 30 a day; the morning check takes about twenty minutes.
- **Evidence:** the matcher's tests; the finance team's weekly summary.

### Contract tests between settlement and ledger
- **Before:** two incidents in one quarter, both caused by a field one service renamed and the other still expected.
- **What was done:** introduced consumer-driven contract tests and ran them on every build of both services.
- **Outcome:** no mismatched-field incident in the following year.
- **Evidence:** incident reports; the contract-test setup in the repo.

---

## Tidewell Retail, Software Developer (2016 - 2019)

### Batch settlement job for 310 stores
- **Before:** a hand-run script, which failed about once a week and needed a developer to rerun it.
- **What was done:** rebuilt it as a scheduled job with retries and a per-store status page.
- **Outcome:** failures dropped to about one a quarter.
- **Evidence:** the ops log for 2018; the job's repo.
