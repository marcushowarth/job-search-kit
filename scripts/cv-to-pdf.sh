#!/usr/bin/env bash
# Export a tailored CV (Jobs/<Company>/cv.md) to the PDF that gets sent:
# Jobs/<Company>/<First>-<Last>-CV.pdf, named from the "# CV - Name (...)" heading.
# The working cv.md keeps internal lines (Source, Note, "> " tailoring notes, repo file references);
# they are stripped from a clean copy first, and the export stops if anything internal is left.
# Needs Node (npx fetches md-to-pdf on first use).
# Usage: scripts/cv-to-pdf.sh Jobs/<Company>/cv.md
set -euo pipefail

src="${1:?usage: cv-to-pdf.sh Jobs/<Company>/cv.md}"
[ -f "$src" ] || { echo "not found: $src" >&2; exit 1; }
dir="$(cd "$(dirname "$src")" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

# Clean copy; the Python prints the output file stem (First-Last-CV).
cat > "$tmp/clean.py" <<'EOF'
import re, sys, os
lines = open(sys.argv[1]).read().splitlines()
m = re.match(r'# CV\s*[-—–]\s*([^(]+?)\s*(\(.*\))?\s*$', lines[0]) if lines else None
if not m:
    sys.exit('first line must look like: # CV - Your Name (Company, Role)')
name = m.group(1).strip()
slug = re.sub(r'[^A-Za-z0-9]+', '-', name).strip('-')
stem = f'{slug}-CV'
out = []
for l in lines:
    if l.startswith('# CV'):
        out.append(f'# CV — {name}'); continue
    if l.startswith(('**Source:**', '**Note:**', '> ')):
        continue
    out.append(l)
    if l.startswith(('**Contact:**', '**Qualifications:**')):
        out.append('')  # own paragraph each, or Markdown runs them together
txt = '\n'.join(out)
txt = re.sub(r' Full quotes in `[^`]+`\.', '', txt)
txt = re.sub(r'\n{3,}', '\n\n', txt)
# Keep headings with what follows them, and don't split a bullet across pages.
css = ('---\n'
       'pdf_options:\n  format: a4\n  margin: 15mm 18mm\n'
       'css: |-\n'
       '  h2, h3, h4 { break-after: avoid; }\n'
       '  h3 + p { break-after: avoid; }\n'
       '---\n\n')
open(os.path.join(sys.argv[2], stem + '.md'), 'w').write(css + txt.strip() + '\n')
print(stem)
EOF
stem="$(python3 "$tmp/clean.py" "$src" "$tmp")"
clean="$tmp/$stem.md"

# Leak check: nothing internal may reach the PDF. Add your own patterns here
# (a ticket prefix, an employer's internal product name) as they come up.
if grep -nE 'EXPAND|cv-stories|cv-base|_leads/|\.md`|#[0-9]{3,}|DRAFT|TODO' "$clean"; then
  echo "internal text left in the CV (lines above); fix cv.md and re-run" >&2
  exit 1
fi

npx --yes md-to-pdf "$clean" >/dev/null
cp "$tmp/$stem.pdf" "$dir/$stem.pdf"
echo "wrote $dir/$stem.pdf"
