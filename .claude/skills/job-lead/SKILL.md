---
name: job-lead
description: Handle any part of a job search kept as Markdown files in a repo: logging a recruiter lead (a LinkedIn message or forwarded email), researching a company, tailoring a CV from a story bank, checking pay against a floor, keeping LinkedIn in step with the CV, or graduating a lead into a full pursuit. Use when the user pastes or describes a recruiter message, says "new lead", "tailor my CV for X", "is this above my floor", "compensation check", or asks to log or track anything job-hunting related. Also use for first-time setup ("get started", "import my CV") and for building up the CV ("extend my CV", "grill me", "what's missing from my CV").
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

## Getting started (first session only)

If `Jobs/candidate.md` still holds the fictional example (an `example.com` address, "Jordan Ellis"), this is a new user. Don't start on leads yet. Set up their files first, one step at a time:

1. **Their current CV.** Ask for it pasted into chat, or the text of a PDF or Word copy. Write it to `Jobs/cv-base.md` in the same shape as the example: summary, skills, experience by role, independent projects. Keep every claim exactly as they gave it. Don't polish or add anything: the base CV is their record, and improving it comes later through the story bank.
2. **Their details.** Ask for what `candidate.md` holds: contact line, where they will work (remote, hybrid, a commuting limit), a pay floor for each, and current salary with the pension split. Run `scripts/job-net-income-calc.py` for their current pay and ask them to compare the net figure with a payslip. Record the difference in `candidate.md`.
3. **LinkedIn.** Ask them to paste the profile text. Save it as `Jobs/_linkedin/snapshot-YYYY-MM-DD.md`, then write `profile.md` with its status table. Note anything on the profile that disagrees with the CV, and ask which is right.
4. **A worklist.** Read the base CV and mark where it is thin: bullets that say what the job was but not what changed. List them for the user, most recent roles first. Create `cv-base-extended.md` from the base CV, with an `[EXPAND: what's missing]` marker at each thin spot, and an empty `cv-stories.md`.
5. **First interview.** Offer to start the story interview (section D) on the most recent role. One story is a good first session.
6. **Clear the example.** Remove Jordan's leads, the `Fennel-and-Rowe` folder and the sample tracker rows once the user's own files are in place.

After that, leads work as in section A.

---

## The usual sequence for a lead

Each lead goes through the same loop. The sections below describe each step:

1. **Intake** (A): paste the message, get a lead file and a tracker row.
2. **Company research** (C), if it looks worth a look.
3. **Pay check** (E), as soon as a figure is known.
4. **Fit against the floor** (A.4): decide whether it's worth more effort.
5. **Gap check and story interview** (D): compare the job description with the story bank, and fill the gaps that matter for this lead.
6. **Tailor and export** (D): build the CV for this lead, send it, and record that in the lead file and tracker.
7. **Graduate** (F) once it becomes a real pursuit.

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

1. **Gap check against the lead.** Read the job description and list what it asks for (stack, domain, ways of working, seniority). For each, name the story in the bank that evidences it, or say there isn't one. Show the user the list: strong matches, thin matches, and gaps. For gaps that matter to this lead, offer a story interview (below) before tailoring. A gap with no evidence stays a gap: say it plainly in the CV or leave it out, never stretch a story to cover it.
2. Create `Jobs/<Company>/cv.md` from `Jobs/_template/cv-version.md` (header and contact line), fill it from `cv-base.md`, then pick two or three stories per recent role from the bank that match the job description (a bank: security, correctness, delivery discipline; a pairing-heavy process: test-first work and review habits).
3. Check contact details against `Jobs/candidate.md`.
4. If tailoring shows a gap in the base CV itself (a stale role description, a missing recent project), fix the base CV too, not just the one-off copy.
5. Export with `bash scripts/cv-to-pdf.sh Jobs/<Company>/cv.md`. Never run a Markdown-to-PDF tool on `cv.md` directly: it would include the internal lines.

### CV output (what a tailored CV folder holds)

- `cv.md`: the **working copy**. Its first lines are internal: a `**Source:**` line, a `**Note:**` line, and `> ` tailoring notes (what changed, when, why). Commit it.
- `<First>-<Last>-CV.pdf`: the **sent copy**, made only by `cv-to-pdf.sh`. It is named after the candidate, not the company or "cv", so it is easy to attach and to file at the recipient's end. The script strips the internal lines into a clean copy, then **stops if anything internal is left** (`[EXPAND]`, repo file names, ticket numbers, "DRAFT"). Commit the PDF too, so there is a record of exactly what went out.
- When a CV is sent, add the date to the lead file and the tracker row ("CV v2 sent 2026-03-04"). If a later version goes out, say which version went to whom.
- No `[EXPAND]` markers, unverified figures or "still unknown" claims in a sent CV. Every bullet traces to a story in the bank or to `cv-base.md`.
- Length: a tailored CV stays about two pages. The extended CV is only for people who ask for depth.
- **Contact line:** the LinkedIn URL is a Markdown link, so it is clickable in the PDF. `Jobs/_template/cv-version.md` has the header to copy.
- **Building against supporting:** "currently building" means what the candidate is building now. Work they only support or maintain is described as "supports". Check the latest notes for what is current before tailoring.

### Story interview (growing the story bank)

The candidate usually can't write good evidence from a blank page, so the agent interviews them, a bit like a patient grilling. Run it when the user asks ("extend my CV", "grill me", "what's missing"), at the end of first-time setup, or when the gap check on a lead finds a gap.

**1. Pick one item from the worklist.** Candidates, in order: an `[EXPAND]` marker in `cv-base-extended.md`; a recent role whose bullets say duties but no outcome; a gap the current lead asks about. Say which one you are taking. One story per round is plenty.

**2. Look before asking.** Check the sources the user has: a work diary or journal, ticket comments, git history (`git log --grep <ticket>`, `git tag --contains`), release notes, performance reviews, old CVs. Read a shared or work system only as far as the user allows. Come to the question with what you found: "The October diary mentions a rewrite of the importer. Is that the one?" is easier to answer than "what did you do in 2022?"

**3. Ask one question at a time,** in plain chat, and wait for the answer. In this order:
- What was the situation before? What hurt, and who noticed?
- What exactly did **you** do, as opposed to the team?
- What changed afterwards? Push for a number, a date or a before-and-after. "Faster" is not an answer: how much faster, measured how?
- Whose idea was it, and who else was involved?
- Where could someone check this (a pull request, a diary entry, an email)?
- What do you not know? (Whether it stuck, what the exact figure was.)

If an answer is vague, ask for one concrete example, or put it under "still unknown". Never invent or round up a figure to make a story stronger.

**4. Write the story** to `cv-stories.md` in the shape of the others: before, what was done, outcome, whose idea, evidence, **honest framing** and **still unknown**. Read the honest-framing line back and ask "would you be comfortable saying that in an interview?" Change it until the answer is yes.

**5. Fold it in.** When a story is strong enough, put it under the right role in `cv-base-extended.md` and remove the matching `[EXPAND]` marker. Then offer the next item, or stop: the user decides how long a session runs.

Rules that apply throughout:
- **Write down where records and memory disagree,** and keep the honest framing to what the evidence shows.
- **Never copy credentials** out of a diary or journal into the repo, even if the page happens to contain some.
- Commit as each story lands.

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
