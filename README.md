# K18 AI Enablement candidate vision

An independent candidate campaign by Russell Dudek for K18's **AI Enablement & Solutions Lead** position.

Expected GitHub Pages route: https://russelldudek.github.io/K18/

The campaign argues that AI earns the right to scale when it fits the real structure of work: business value, data readiness, human authority, production ownership, and adoption. The central interactive artifact, the **AI Molecular Fit Contract**, lets a visitor test how those five bonds change the recommended operating mode for an illustrative use case.

## Campaign routes

- Candidate vision: `index.html`
- Role-aligned resume: `resume.html`
- Cover letter: `cover-letter.html`
- Interview thesis brief: `interview-brief.html`
- 90-day entry plan: `90-day-plan.html`
- AI Molecular Fit Canvas: `use-case-canvas.html`

Every print-oriented route links to a generated PDF under `docs/`. The resume is exactly two pages and the cover letter is exactly one page.

## Public role source

https://job-boards.greenhouse.io/k18inc/jobs/5224116008

## Brand asset note

The K18 Biomimetic Hairscience logo in `assets/brand/` is an unmodified transparent PNG served by the official K18 Shopify property and used only for nominative identification of the target employer. Full provenance, source-sampled color values, typography evidence, and the independent-candidate distinction are documented in `brand-intelligence.md`.

## Candidate-work distinction

This repository is an independent candidate work product by Russell Dudek. It is not an official K18 publication, is not sponsored or endorsed by K18 or Unilever, and does not claim access to K18's non-public systems, data, workflows, or current AI portfolio.

## Local verification

```bash
npm test
npm run audit
python3 scripts/build_pdfs.py
```

The campaign is intentionally dependency-light: static HTML, shared CSS, vanilla JavaScript, and deterministic PDF generation with Python/ReportLab.
