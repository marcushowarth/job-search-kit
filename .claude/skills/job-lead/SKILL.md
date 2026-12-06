---
name: job-lead
description: Handle any part of a job search kept as Markdown files in a repo: logging a recruiter lead (a LinkedIn message or forwarded email), researching a company, tailoring a CV from a story bank, checking pay against a floor, keeping LinkedIn in step with the CV, or graduating a lead into a full pursuit. Use when the user pastes or describes a recruiter message, says "new lead", "tailor my CV for X", "is this above my floor", "compensation check", or asks to log or track anything job-hunting related.
---

# Job Lead and CV Pipeline

One pipeline, several entry points. A lead moves through: **intake, (research), (compensation check), fit assessment, tracker row, (reply), (graduate to a full pursuit)**. Which steps apply depends on what was asked. Always do the intake and the tracker row for a new lead, even a rejected one: the audit trail has value whatever the outcome.

Everything lives in the repo as Markdown. Gmail and LinkedIn are read-only *input* channels: never compose or store output there. A request to "draft a reply" means writing it into the lead's `.md` file, never creating a mail draft.

## Setup this skill expects

Paths below are relative to the repo root. The folder names are defaults: if yours differ, change them throughout this file and in `scripts/cv-to-pdf.sh`.

```
Jobs/
  candidate.md            contact details, pay floor, current take-home baseline (read first)
  tracker.md              one row per lead
  cv-base.md              the standard CV, source of truth for tailored versions
  cv-base-extended.md     the technical-depth CV, with outcome stories folded in
  cv-stories.md           the story bank (before, what was done, outcome, evidence, honest framing)
  _leads/                 one file per lead, dated
  _linkedin/profile.md    the LinkedIn profile as it should read, with a status table
  _template/              lead, company-research, cv-version, cover-letter, checklist
  <Company>/              a graduated pursuit (job-lead.md, company-research.md, cv.md, sent PDF)
scripts/
  job-net-income-calc.py  UK net monthly take-home for a salaried lead
  cv-to-pdf.sh            tailored cv.md to the sent PDF, with a leak check
```

## Always available first: floor and identity

- **Floor and baseline:** read `Jobs/candidate.md`. Flag anything below the floor before spending more effort on a lead. The user may still want it logged for the audit trail, so say so and carry on.
- **Contact details** on any CV, cover letter or reply: check them against `Jobs/candidate.md` before generating output. Never trust a value copied from an older CV.

---

## A. New lead intake (always do this first)

1. **Duplicate check.** The same lead often arrives through more than one channel (pasted from LinkedIn, then forwarded as an email). Skim recent `Jobs/_leads/` filenames and `Jobs/tracker.md` for the same recruiter, company or role before writing anything. If it is the same lead with nothing new, say so and don't log it twice.
2. **Spam-signal check.** Several of these together mean platform marketing dressed up as a personal approach: generic personalisation, a first-name-only "recruiter", several loosely related roles bundled in one message, heavy platform branding or sign-up calls to action, a link to a platform listing rather than a direct recruiter. If they match, say so in the lead file's opening line instead of treating it as an equal-confidence lead.
3. **Compensation check,** only if a rate or salary was stated (section E). If pay isn't disclosed yet, note that under "Next steps" rather than guessing.
4. **Fit against the floor.** One honest paragraph: pay against the floor, stack and domain strengths from `cv-base.md`, and real gaps, not hedged. Keep the tone consistent with recent leads in the tracker.
5. **Write the lead file** at `Jobs/_leads/<date>-<recruiter-or-company>-<gist>.md` from `Jobs/_template/lead.md`.
6. **Add a tracker row,** whatever the outcome. Status starts at `Research`, or `Closed` straight away for an obvious decline or an audit-only case such as a below-floor rate.
7. **Draft a reply only if asked,** or if the framing implies one (declining but keeping the door open; a clarifying question before sending a CV). Plenty of leads sit at "logged, not yet actioned" with no reply written.

Statuses progress `Research, Interested, Applied, Interview, Offer, Closed`. A same-day decline is logged as `Closed` directly.

---

## B. Processing a backlog

There is no LinkedIn API in the loop, so leads arrive by being **pasted into chat** (the usual case: process each through section A as it comes) or as a **forwarded email** (read it only if asked). If several arrive together, give each its own lead file and tracker row, in the order given. Don't batch them into one file.

---

## C. Company research

Output: `Jobs/<Company>/company-research.md` (from `Jobs/_template/company-research.md`) and a tracker row.

1. **Get the role list.** Many careers pages sit on an applicant-tracking system with a public JSON feed: Ashby `https://api.ashbyhq.com/posting-api/job-board/<slug>?includeCompensation=true`, Greenhouse `https://boards-api.greenhouse.io/v1/boards/<slug>/jobs`, Lever `https://api.lever.co/v0/postings/<slug>`. Otherwise read the careers page.
2. **Read the role pages in parallel.** For each: responsibilities, required against nice-to-have, seniority signals, distinctive wording.
3. **Fill the template.** Prioritise what they actually ship (not the pitch), the tech stack (mark inferred against stated), an open-roles table with a differentiator column, the axes that separate the roles, and an honest fit assessment.

File it even if you are only researching and not applying: the differentiator notes have future value.

---

## D. CV tailoring

Two CVs and one story bank. Pick deliberately:

- `cv-base.md`: the standard version and the source of truth for most tailored copies.
- `cv-base-extended.md`: the technical-depth version, with outcome stories filled in. Use it for recruiters and hiring managers who ask for evidence of *how* the candidate works, not just a skills list. Any `[EXPAND]` marker left in it has no evidence yet: drop it from anything sent.
- `cv-stories.md`: **the story bank.** Each story has the before state, what the candidate did, the outcome, the evidence, an **honest framing** line and a **still unknown** line. Tailored bullets come from here, using the honest framing wording. Never claim beyond it: an item under "still unknown" is not a claim.

Steps:

1. Create `Jobs/<Company>/cv.md` from `Jobs/_template/cv-version.md` (header and contact line), fill it from `cv-base.md`, then pick two or three stories per recent role from the bank that match the job description (a bank: security, correctness, delivery discipline; a pairing-heavy process: test-first work and review habits).
2. Check contact details against `Jobs/candidate.md`.
3. If tailoring shows a gap in the base CV itself (a stale role description, a missing recent project), fix the base CV too, not just the one-off copy.
4. Export with `bash scripts/cv-to-pdf.sh Jobs/<Company>/cv.md`. Never run a Markdown-to-PDF tool on `cv.md` directly: it would include the internal lines.

### CV output (what a tailored CV folder holds)

- `cv.md`: the **working copy**. Its first lines are internal: a `**Source:**` line, a `**Note:**` line, and `> ` tailoring notes (what changed, when, why). Commit it.
- `<First>-<Last>-CV.pdf`: the **sent copy**, made only by `cv-to-pdf.sh`. It is named after the candidate, not the company or "cv", so it is easy to attach and to file at the recipient's end. The script strips the internal lines into a clean copy, then **stops if anything internal is left** (`[EXPAND]`, repo file names, ticket numbers, "DRAFT"). Commit the PDF too, so there is a record of exactly what went out.
- When a CV is sent, add the date to the lead file and the tracker row ("CV v2 sent 2026-03-04"). If a later version goes out, say which version went to whom.
- No `[EXPAND]` markers, unverified figures or "still unknown" claims in a sent CV. Every bullet traces to a story in the bank or to `cv-base.md`.
- Length: a tailored CV stays about two pages. The extended CV is only for people who ask for depth.
- **Contact line:** the LinkedIn URL is a Markdown link, so it is clickable in the PDF. `Jobs/_template/cv-version.md` has the header to copy.
- **Building against supporting:** "currently building" means what the candidate is building now. Work they only support or maintain is described as "supports". Check the latest notes for what is current before tailoring.

### Growing the story bank (story extraction)

When a story is missing, or the candidate mentions an achievement in passing, add it to the bank:

- **Ask one question at a time,** in plain chat: the before state, what they did, the outcome, whose idea it was.
- **Check the sources before asking them to remember:** a work diary or journal, ticket comments, git history (`git log --grep <ticket>`, `git tag --contains`), release notes, performance reviews, old CVs. Where a source is a shared or work system the candidate may not own, read it only as they allow.
- **Write down where records and memory disagree.** Keep the honest framing to what the evidence shows.
- **Never copy credentials** out of a diary or journal into the repo, even if the page happens to contain some.
- Commit as each story lands. When a story is strong enough, fold it into the extended CV.

### LinkedIn profile (`Jobs/_linkedin/`)

- `profile.md` is the profile as it should read, one section per LinkedIn section, condensed from the extended CV. A status table at the top marks each section `to apply`, `applied <date>` or `no change`. There is no sync: the candidate pastes each section by hand and marks it applied.
- **Keep it in step with the CV.** Whenever `cv-base.md` or `cv-base-extended.md` changes in a way a LinkedIn reader would see (a new role, current work, a headline outcome), update the matching section in the same change, set it back to `to apply`, and say which sections to paste.
- Follow the public-profile rules at the top of `profile.md`: nothing confidential from an employer or client, no security-testing specifics, no non-public product names, plain text.
- `snapshot-YYYY-MM-DD.md` files are captures of the live profile at a point in time. Never edit one; take a new snapshot when the candidate pastes the profile in.

---

## E. Compensation check

Run as soon as a lead states a rate or salary, before writing the fit-against-floor paragraph. **Never estimate with mental arithmetic.** A plain day-rate multiplied by working days overstates a contract's worth by around ten percent, and can make a below-floor lead look above it.

- **Salaried or permanent:** `python3 scripts/job-net-income-calc.py --salary <N> --employee-pension-pct <N> --employer-pension-pct <N>`, then compare the net monthly figure with the baseline in `Jobs/candidate.md`.
- **Contract or day rate:** use a real IR35 calculator (Ltd company, daily, outside or inside IR35 as it applies). It models running costs and unbilled downtime that the script does not.
- **Commute cost,** if the role is outside your town or needs a car: factor it in separately. Neither tool models it.
- Compare the result with the floor, and put the actual figure in the lead file and the tracker, not the headline rate.

Full checklist: `Jobs/_template/checklist.md`.

---

## F. Graduating a lead to a full pursuit

Trigger: the client or company is confirmed, the salary is known and a CV is being tailored. It has become a real pursuit, not a speculative one.

1. Create `Jobs/<Company>/` with `job-lead.md` (the promoted lead content), `company-research.md` if done, and `cv.md` with its exported PDF.
2. **Reduce the `_leads/` file to a stub:** keep the title and a `**Graduated <date> -> [Jobs/<Company>/](../<Company>/job-lead.md)**` line. Delete the duplicated details, reply and outcome, which now live in the graduated folder. Never delete the `_leads/` file itself: the stub keeps it discoverable from one place.
3. Point the tracker row at the new folder.

---

## Always: the tracker row

Every branch above ends with a `Jobs/tracker.md` row or a status update. It is the one place that gives an at-a-glance view across every lead, whatever stage it has reached.
