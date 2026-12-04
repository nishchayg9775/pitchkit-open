# PitchKit Open

Free, accessible, code-based pitch-deck and social-carousel templates for
founders, freelancers and small teams. Built with plain HTML and CSS design
tokens, print-ready layouts, and colour palettes whose contrast ratios are
computed, not guessed.

No build step. No webfonts. No hotlinked assets. Open a file, replace the
fictional sample content with your own, print or screenshot.

## Preview

From this folder:

```bash
python3 -m http.server
```

Then open the local address the command prints (usually
`http://localhost:8000`) in your browser. The gallery at `index.html` links
every template, the component snippets and the palette library. Opening
`index.html` directly from disk also works.

To export:

- **Pitch decks** (16:9): print from the browser, one slide per landscape
  page. Background graphics should be enabled in the print dialog.
- **Carousels** (4:5 portrait): print one slide per portrait page, or
  screenshot each slide for social posting.

## What is inside

| Path | Contents |
| --- | --- |
| `index.html` | Static preview gallery linking everything |
| `templates/pitch-decks/fintech-product/` | 6-slide fintech investor deck |
| `templates/pitch-decks/saas-metrics/` | 6-slide SaaS metrics / investor update deck |
| `templates/pitch-decks/agency-proposal/` | 6-slide agency and freelancer proposal deck |
| `templates/carousels/educational-tips/` | 6-slide educational tips carousel |
| `templates/carousels/product-launch/` | 5-slide product launch carousel |
| `templates/carousels/case-study/` | 6-slide case-study / result carousel |
| `components/` | KPI card, pricing table, testimonial, roadmap, comparison table, CTA slide |
| `palettes/` | 12 palettes, 43 contrast pairs, `palettes.json` data |
| `assets/css/tokens.css` | Design tokens: type, spacing, colour, focus, reduced motion |
| `assets/css/slides.css` | Slide geometry, folios, print rules |
| `schema/template-metadata.schema.json` | Metadata schema every template ships |
| `tools/validate.py` | Stdlib-only validator (see below) |
| `docs/good-first-issues.md` | Seed contributor issues |
| `docs/labels.md` | Issue and PR label list |

Each template folder contains `index.html` and `metadata.json`. The metadata
records the author, MIT licence confirmation, sample-data labelling,
accessibility notes and the measured contrast pairs the template relies on.

## Sample data

Every company, person, figure, price and quote in the templates is
**fictional sample data**, labelled as sample on the slides themselves.
Replace all of it before real use. Never present the sample numbers as real
results, and only use testimonials you have permission to publish.

## Accessibility

Templates aim for WCAG 2.x AA as a floor:

- Semantic landmarks, one `h1` per page, headings in order
- Text contrast of at least 4.5:1 for every listed pair, recomputed by the
  validator from the hex values
- Charts with labelled values and text descriptions; meaning never carried
  by colour alone
- Visible keyboard focus, `prefers-reduced-motion` support, skip links
- Responsive slides that grow instead of clipping on narrow screens
- Print stylesheets: decks landscape, carousels portrait

Accessibility is a practice, not a badge. If you find a barrier, please open
an issue; fixes are welcome contributions.

## Validate

```bash
python3 tools/validate.py
```

Checks metadata against the schema fields, required files and structure,
that HTML/CSS contains no external URLs or hotlinks, that internal links
resolve, and that every contrast ratio in `palettes/palettes.json` and the
metadata files recomputes correctly from its hex pair. Exits non-zero on
any failure.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for originality and rights rules,
AI-disclosure expectations, quality gates and review cadence. New template,
palette, component, documentation and accessibility contributions are all
welcome. Start with [docs/good-first-issues.md](docs/good-first-issues.md).

Please read the [Code of Conduct](CODE_OF_CONDUCT.md) before participating.

## Licence

MIT. See [LICENSE](LICENSE). Copyright (c) 2026 Nishchay Gupta.

You may use these templates for commercial work, including client decks and
paid campaigns, under the MIT terms. Keep the licence notice in copies of
the software itself; your finished deck content is yours.
