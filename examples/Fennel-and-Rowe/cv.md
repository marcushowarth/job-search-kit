# CV - Jordan Ellis (Fennel & Rowe, Senior Backend Engineer)

**Source:** `Jobs/cv-base.md` + stories from `Jobs/cv-stories.md`
**Contact:** jordan.ellis@example.com | +44 7700 900123 | [linkedin.com/in/jordan-ellis-example](https://www.linkedin.com/in/jordan-ellis-example/)
**Note:** Check contact details against `Jobs/candidate.md` before generating a CV version.
**Qualifications:** BSc (Computer Science), University of Salford; AWS Certified Developer - Associate (2023)

> Tailoring notes (internal, stripped from the PDF). v2, 2026-02-12: settlements role, so the summary leads with payments and reconciliation. Picked the reconciliation story and the test-pipeline story for Brightwater, and the batch-settlement story for Tidewell. Dropped the mobile app work. Kotlin is stated as side-project use only.

---

## Professional Summary

Backend engineer with nine years in payments and healthcare software, mostly on the money-moving side: settlement, reconciliation and the pipelines that keep them honest. Likes small, well-tested services and being the person who finds out why the totals don't match.

Currently a senior engineer at Larkfield Health, building appointment and billing services in Java and Kotlin.

## Experience

### Senior Backend Engineer, Larkfield Health (2023 - present)

- Built the billing service that replaced a nightly spreadsheet export: invoices are now created from appointment events within a minute, and finance reconcile against it daily.
- Moved the team's test suite onto a shared pipeline so every change runs the full integration tests; a run that took an afternoon by hand takes 14 minutes.
- Two years of Kotlin on side projects, and the new billing service's rules engine is in Kotlin.

### Backend Engineer, Brightwater Payments (2019 - 2023)

- Replaced the manual end-of-day reconciliation with an automated match: unmatched items fell from around 400 a day to under 30, and the finance team's morning check dropped from two hours to twenty minutes.
- Introduced contract tests between the settlement and ledger services after two mismatched-field incidents in a quarter; there were none in the following year.

### Software Developer, Tidewell Retail (2016 - 2019)

- Built the batch settlement job for 310 stores, replacing a hand-run script, and cut settlement failures from about one a week to about one a quarter.

## Skills

**Languages and frameworks:** Java, Kotlin, Spring Boot, JPA/Hibernate, REST, Kafka
**Data and infrastructure:** PostgreSQL, AWS (ECS, RDS, S3), Docker, Terraform (basic)
**Practice:** test-first development, contract testing, pair programming, writing things down
