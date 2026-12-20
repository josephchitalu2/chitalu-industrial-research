# Chitalu Research — Industrial Systems & Engineering

A professional, content-led research portal for a programme examining industrial operations, systems integration, autonomous and adaptive systems, industrial cybersecurity, and engineering capability through an initial Zambia–Germany comparative lens.

> **Publication status:** Programme establishment. The public website describes research scope and planned work. It does not claim that field assessments have been completed, that industrial sites have granted access, or that findings have been independently reviewed.

## Project principles

- Evidence before intervention; do not presume automation or AI is the appropriate solution.
- Distinguish observed facts, attributed reports, analytical assessments and unknowns.
- Publish limitations, uncertainty, corrections and negative findings.
- Treat safety, security, reliability, maintainability and lifecycle cost as first-class concerns.
- Keep confidential industrial evidence and personal information out of the public repository.
- Treat the website as a research publication, not a personal portfolio or a claim of institutional accreditation.

## Technology

- Static HTML, CSS and browser JavaScript.
- No framework, runtime API, database, analytics package or build step.
- Semantic, responsive markup and accessible navigation.
- CSS/SVG visual system; no remotely hosted fonts, scripts or image dependencies.
- Progressive enhancement for reveal-on-scroll animation and mobile navigation.
- `prefers-reduced-motion` support.
- Research documents are version-controlled Markdown under `public/research/` and are published as readable source documents.

## Local preview

Python 3 is sufficient:

```bash
python3 -m http.server 8000 --directory public --bind 127.0.0.1
```

Open `http://127.0.0.1:8000/`.

## Validation

Run the local-link and asset checker:

```bash
python3 scripts/check_site.py
```

The checker validates local references and required core files. It does not replace browser, accessibility, security or content review.

## Repository structure

```text
public/
  index.html                 Public research landing page
  assets/css/site.css        Visual system and responsive layout
  assets/js/site.js          Progressive enhancement and motion
  assets/visuals/mark.svg    Local brand mark
  research/                  Public, version-controlled research documents
scripts/
  check_site.py              Local HTML reference checker
README.md
CLOUDFLARE_DEPLOYMENT.md
CONTRIBUTING.md
CHANGELOG.md
```

Only material placed in `public/` is deployed by Cloudflare Pages. Keep sensitive or unpublished working material outside the public repository entirely, using an appropriately protected private storage location.

## Deployment

The intended hosting platform is Cloudflare Pages with GitHub integration. The repository is deliberately static: no build command is required and the deployment output directory is `public`.

See [Cloudflare deployment instructions](CLOUDFLARE_DEPLOYMENT.md).

## Current release scope

The initial release contains a research-programme landing page and draft research documents. Study 01 is at protocol-development stage. The autonomous-systems and industrial-cybersecurity studies are research designs, not completed empirical investigations. No industrial partner, site access, formal affiliation or independent review is claimed.
