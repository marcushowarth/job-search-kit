# Job search kit

![Claude Code](https://img.shields.io/badge/Claude%20Code-D97757?logo=claude&logoColor=white)
![Markdown](https://img.shields.io/badge/Markdown-000000?logo=markdown&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green)

A job search run as a folder of Markdown files, with a Claude Code skill that keeps it tidy. Adapted from the setup I use myself. Every name, company and number in the examples is invented.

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

A tailored CV picks two or three stories per recent role and uses the honest-framing line as written. That keeps claims inside what the evidence supports. When the agent finds a gap, it asks you one question at a time, and checks your own records before asking you to remember.

See [`examples/cv-stories.md`](examples/cv-stories.md).

## What's here

```
skill/job-lead/SKILL.md      the Claude Code skill: intake, research, CV tailoring, pay check, graduation
templates/                   lead file, company research, CV version, cover letter, pay checklist
scripts/
  job-net-income-calc.py     UK net monthly take-home for a salary and pension split
  cv-to-pdf.sh               tailored cv.md to the sent PDF, with a leak check
examples/                    a fictional candidate, Jordan Ellis, showing every file filled in
```

The example candidate has a pay floor, a base CV, an extended CV, a story bank, a LinkedIn profile, a tracker, one lead that was declined and one that became a real pursuit with a tailored CV.

## Setting it up

1. Copy `skill/job-lead/` to `.claude/skills/job-lead/` in the repo you will keep your search in.
2. Copy `scripts/` to the repo root, and `templates/` to `Jobs/_template/`.
3. Copy the files from `examples/` into `Jobs/`, then replace the fictional content with your own. Start with `Jobs/candidate.md`: your contact details, your pay floor and your current take-home, which the skill reads on every lead.
4. Ask Claude Code about a lead: paste a recruiter message and say "log this lead".

The skill expects the layout in its **Setup** section. Rename folders if you like, and change the paths in `SKILL.md` to match.

You need Python 3 for the pay script, and Node for the PDF export (`npx` fetches `md-to-pdf` the first time).

## Things to change for yourself

- **Pay script:** the tax and National Insurance figures are England 2024/25. Check them against HMRC's current rates and edit the constants at the top. Run it once against a real payslip and note the difference in `Jobs/candidate.md`. For contract or day-rate work, use a real IR35 calculator, not this script.
- **Leak check:** `cv-to-pdf.sh` stops on a few internal markers (`EXPAND`, file names, ticket numbers, `DRAFT`). Add your own, such as an employer's internal product name, to the pattern in the script.
- **Public profile rules:** the LinkedIn file starts with rules about what must not go on a public profile. Write yours there, particularly anything an employer or client would consider confidential.
- **Sources for stories:** the skill suggests where to look for evidence (a work diary, ticket comments, git history). Keep the ones you actually have, and don't copy credentials out of a diary into the repo.

## Licence

[MIT](LICENSE)
