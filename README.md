# Job search kit

![Claude Code](https://img.shields.io/badge/Claude%20Code-D97757?logo=claude&logoColor=white)
![Markdown](https://img.shields.io/badge/Markdown-000000?logo=markdown&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green)

A job search run as a folder of Markdown files, plus a Claude Code skill that keeps it tidy. Adapted from a setup I use myself. Every name, company and number in here is invented.

It handles the parts of a search that otherwise live in your head or a messy inbox:

- **Leads:** a recruiter message becomes a dated lead file and a tracker row, even when you decline, so there is a record of who said what.
- **Pay:** a script turns a stated salary into UK take-home pay, so it can be compared with what you earn now instead of with a headline figure.
- **CVs:** a base CV, an extended CV with the evidence in it, and a **story bank** that each tailored CV draws from.
- **Sent copies:** a script exports the tailored CV to a PDF named after you, and refuses to if anything internal is left in it.
- **LinkedIn:** a profile file with a status table, kept in step with the CV.

## The idea that makes it work: the story bank

CV bullets get vague when they are written from memory. The bank holds each achievement as a small record:

| Field | What goes in it |
|---|---|
| Before | What things were like when you started |
| What you did | You, not the team |
| Outcome | The number or the change |
| Evidence | Where it can be checked: a pull request, a diary entry, an email |
| **Honest framing** | The exact wording a CV is allowed to use |
| **Still unknown** | What you don't know yet: not a claim until someone finds out |

A tailored CV picks two or three stories per recent role and uses the honest-framing line as written. That keeps claims inside what the evidence supports. The bank is filled by a **story interview**: the agent picks a thin spot in your CV, checks your own records first (a work diary, ticket comments, git history), then asks one question at a time (what was it like before, what did you do, what changed, how would someone check). It writes the story, reads the honest-framing line back, and asks whether you'd say it in an interview. See [A first session](#a-first-session-step-by-step).

See [`Jobs/cv-stories.md`](Jobs/cv-stories.md).

## What's in this repo

The repo is laid out the way the files should land in yours, so you copy folders across rather than rearranging them:

```
.claude/skills/job-lead/SKILL.md   the skill: intake, research, CV tailoring, pay check, graduation
scripts/
  job-net-income-calc.py           UK net monthly take-home for a salary and pension split
  cv-to-pdf.sh                     tailored cv.md to the sent PDF, with a leak check
Jobs/                              your job-search folder, here filled in for a fictional candidate
  candidate.md                     contact details, pay floor, current take-home (the skill reads it first)
  tracker.md                       one row per lead
  cv-base.md, cv-base-extended.md  the standard CV and the one with evidence in it
  cv-stories.md                    the story bank
  _leads/                          one file per lead
  _linkedin/profile.md             the profile as it should read, with a status table
  _template/                       blank lead, company research, CV version, cover letter, pay checklist
  Fennel-and-Rowe/                 a lead that became a real pursuit, with its tailored CV
```

**`Jobs/` is yours to create.** It doesn't exist in your repo yet. Copying this repo's `Jobs/` folder gives you the structure with a made-up candidate, Jordan Ellis, in every file. You then overwrite Jordan's content with your own. Keep Jordan's files open beside yours the first time: they show what each file should look like once filled in.

## Setting it up in your own agent repo

You need a repo (or folder) that your coding agent works in and that you are happy to keep private: the files will hold your CV, your pay floor and recruiters' names. Use any private repo you already have, or make a new one for this.

1. **Put the skill where your agent finds skills.** For Claude Code that is `.claude/skills/job-lead/SKILL.md` at the root of your repo, so copy `.claude/skills/job-lead/` across. The skill is plain instructions in Markdown, so another agent can use it too: point its rules or instructions file at the same text.
2. **Copy `scripts/`** to the root of your repo.
3. **Copy `Jobs/`** to the root of your repo. This creates the folder.
4. **Replace the fictional content,** starting with `Jobs/candidate.md`: your contact details, your pay floor and your current take-home. The skill reads that file on every lead. Then replace `cv-base.md` with your own CV, and clear out `_leads/`, `Fennel-and-Rowe/` and the rows in `tracker.md`.
5. **Start a session** and say "get started with the job search". The skill notices the files are still the fictional example and walks you through the rest (next section).

If you'd rather use different folder names (`Jobs/` is a default), change the paths in `SKILL.md` and in `scripts/cv-to-pdf.sh` to match.

You need Python 3 for the pay script, and Node for the PDF export (`npx` fetches `md-to-pdf` the first time).

## A first session, step by step

What happens when you say "get started with the job search". You do the talking, the agent does the filing.

1. **Bring your current CV.** Paste it, or paste the text from your PDF. The agent writes it to `Jobs/cv-base.md` as you gave it, without polishing. This is your record; improving it comes later.
2. **Give your details.** It asks where you'll work (remote, hybrid, a commute limit), your pay floor for each, and your current salary and pension split. It runs the pay script for your current pay and asks you to compare the result with a payslip, so you know how far to trust it.
3. **Paste your LinkedIn profile** (optional). It saves a snapshot, writes the profile file, and points out anywhere the profile and CV disagree.
4. **See the worklist.** The agent reads your CV and lists the thin spots: bullets that say what the job was but not what changed. These become `[EXPAND]` markers in `cv-base-extended.md`, most recent roles first.
5. **Do the first story interview.** It takes the most recent role and goes one question at a time: before, what you did, what changed, whose idea, where it can be checked, what you don't know. One story is a good first session. Say "stop" whenever you like.
6. **Clear the example.** Jordan's leads, the sample pursuit folder and the sample tracker rows are removed.

## For each lead after that

Each recruiter message or job you spot goes round the same loop. You can stop after any step.

1. **Paste the message** and say "log this lead". It checks for a duplicate, writes a file in `_leads/` and adds a tracker row, even if you're going to decline.
2. **Research the company** ("research this company"): what they ship, the stack, the open roles and how they differ.
3. **Check the pay** as soon as a figure is known. The agent runs the script, or points you to a contractor calculator for day rates, and compares real take-home with your floor, not the headline number.
4. **Decide.** The lead file ends with an honest fit paragraph. A below-floor lead is logged as closed, with a short reply if you want one.
5. **Check the CV against the job.** The agent lists what the job description asks for and which story evidences each point. You see strong matches, thin ones and gaps.
6. **Close the gaps that matter.** For a gap that's relevant to this job, it runs a short story interview before tailoring. If you have no evidence, the CV says so plainly or leaves the point out.
7. **Tailor and send.** It builds `Jobs/<Company>/cv.md` from your base CV and the stories that fit, and exports a PDF named after you, refusing if any internal note is left in it. It records the date sent in the lead file and the tracker.
8. **Graduate it** once it's a real pursuit: the lead gets its own folder, and the lead file becomes a stub that points to it.

## Things to change for yourself

- **Pay script:** the tax and National Insurance figures are England 2024/25. Check them against HMRC's current rates and edit the constants at the top. Run it once against a real payslip and note the difference in `Jobs/candidate.md`. For contract or day-rate work, use a real IR35 calculator, not this script.
- **Leak check:** `cv-to-pdf.sh` stops on a few internal markers (`EXPAND`, file names, ticket numbers, `DRAFT`). Add your own, such as an employer's internal product name, to the pattern in the script.
- **Public profile rules:** `Jobs/_linkedin/profile.md` starts with rules about what must not go on a public profile. Write yours there, particularly anything an employer or client would consider confidential.
- **Sources for stories:** the skill suggests where to look for evidence (a work diary, ticket comments, git history). Keep the ones you actually have. Never copy credentials out of a diary into the repo, and don't copy anything from an employer's systems that you aren't allowed to keep.

## Licence

[MIT](LICENSE)
