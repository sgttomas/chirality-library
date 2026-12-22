---
name: human-team-courses-maintaining
description: Maintaining the course series.
metadata:
  kind: instruction
  surface: reference
---
# Maintaining the course series

This file is for maintainers. It is not part of the learner series; do not render or publish it as a course page.

The Markdown files here and in `courses/` and `instructors/` supply *Project Practice for Human-Agent Teams*. The separate [Course I](extended-agency/course-01.md) and [common guide](extended-agency/instructor-guide.md) in `extended-agency/` begin *Professional Engineering through Extended Agency*. Each HTML file renders its matching source as a self-contained reading edition. External references need a network connection.

## Render the reading editions

The renderer uses the dependencies in `../alignment-manual/requirements.txt`. Run these commands from the repository root:

```sh
python3 -m venv /tmp/chirality-course-renderer
/tmp/chirality-course-renderer/bin/python -m pip install -r docs/alignment-manual/requirements.txt
```

Render the learner and instructor files with the edition basis below. For a later revision, restrict the sample loop to changed sources. For changed sources, commit the Markdown first, then set the basis date and the full commit containing those exact source bytes. Regenerate only affected reading editions; preserve unchanged renderings and their source identities. The values below describe the original course rendering basis, not a default for later changes.

```sh
/tmp/chirality-course-renderer/bin/python - <<'PY'
from pathlib import Path
import subprocess
root = Path('docs/human-team-courses')
for source in sorted(root.rglob('*.md')):
    if source.name == 'MAINTAINING.md' or 'extended-agency' in source.parts:
        continue
    output = source.with_name('index.html') if source.name == 'README.md' else source.with_suffix('.html')
    subprocess.run([
        '/tmp/chirality-course-renderer/bin/python',
        'docs/alignment-manual/render_manual.py',
        '--source', str(source), '--output', str(output),
        '--basis-date', '2026-10-25',
        '--basis-revision', 'b50a2116352fd7a2bd5ddbeec7b6b6037e86deeb',
        '--edition-label', 'Human-agent team courses', '--metadata-at-end',
    ], check=True)
PY
```

For a changed source in `extended-agency/`, give the same renderer the committed source path, date and revision. Use the [first readings label](../alignment-manual/README.md#read-and-render) and keep the HTML beside the source with the same stem.

Each source fingerprint identifies the rendered Markdown bytes. Check all maintained source/HTML pairs after an edit, including README.md → index.html. For unchanged pages use the date, revision and label recorded in their HTML with `--check`. Preserve the existing source identity.

After a source change, regenerate the affected HTML. Check navigation and content at desktop and narrow widths. Check print layout before distributing a printed copy.

Earlier website copies used a pinned selection of the Project Practice
sources. A future selection needs its own publication decision. Keep
this maintainer guide out of learner material and select the separate
`extended-agency/` readings only if included in that decision.
