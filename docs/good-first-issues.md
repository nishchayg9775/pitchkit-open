# Seed good-first-issues

Twelve real, scoped starter issues, drafted for the issue tracker. Each one
names the problem, the exact files to touch, an acceptance checklist, a
difficulty estimate and the skills needed. Copy an entry into a new issue
when opening it; keep 8 to 15 good-first-issues open at a time and
replenish from real roadmap gaps.

Every contribution must follow [CONTRIBUTING.md](../CONTRIBUTING.md):
original work or rights to license under MIT, AI assistance disclosed,
fictional sample data labelled, and `python3 tools/validate.py` passing.

---

## 1. Hindi getting-started guide

- **Problem:** Many first-time users and contributors are more comfortable
  reading Hindi (Roman script) than English documentation. There is no
  Hindi guide to previewing and customising a template.
- **Files:** create `docs/getting-started-hi.md`; link it from `README.md`
  and `CONTRIBUTING.md`.
- **Acceptance checklist:**
  - [ ] Covers preview (`python3 -m http.server`), replacing sample data,
        printing decks and carousels, and running the validator
  - [ ] Written in Roman-script Hindi, reviewed by a fluent speaker
  - [ ] No machine-translated passages left unreviewed; disclose tool use
        in the PR
  - [ ] Links from README and CONTRIBUTING resolve
- **Difficulty:** Easy. **Skills:** documentation, Hindi writing.

## 2. Bar chart component with data table fallback

- **Problem:** Templates hand-roll SVG charts. A reusable bar chart
  component with labelled values and an accompanying data table would make
  accessible charts the default.
- **Files:** create `components/bar-chart.html`; add it to
  `components/index.html` and `components/metadata.json` slide count.
- **Acceptance checklist:**
  - [ ] Inline SVG bars with visible value labels, `role="img"` and a text
        description
  - [ ] Same data as a real `<table>` with caption and scoped headers
  - [ ] Fictional sample data, labelled; meaning not carried by colour
        alone
  - [ ] Validator passes; screenshot or preview note in the PR
- **Difficulty:** Medium. **Skills:** HTML, CSS, SVG, accessibility.

## 3. Agenda / contents slide component

- **Problem:** Longer decks need an agenda slide; none of the templates or
  components provide one, so users improvise inconsistent versions.
- **Files:** create `components/agenda-slide.html`; add it to
  `components/index.html`.
- **Acceptance checklist:**
  - [ ] Ordered list of sections with numbers, current-section state stated
        in text (not colour alone)
  - [ ] Works at 16:9 and stacked on narrow screens
  - [ ] Sample section names, clearly fictional
  - [ ] Validator passes
- **Difficulty:** Easy. **Skills:** HTML, CSS.

## 4. High-contrast dark palette

- **Problem:** The palette library has dark families (Night Launch, Ledger
  Deep) but no palette designed for AAA body text (7:1 or better) on dark
  slides, which low-vision users and bright-room projectors need.
- **Files:** `palettes/palettes.json`, `palettes/index.html`,
  `palettes/metadata.json` (slide count).
- **Acceptance checklist:**
  - [ ] At least three foreground/background pairs, each 7:1 or better,
        ratios computed from the hex values
  - [ ] Usage notes say what each pair is for
  - [ ] `python3 tools/validate.py` recomputes and passes
- **Difficulty:** Easy. **Skills:** colour, accessibility basics.

## 5. Printing guide

- **Problem:** Print behaviour exists (decks landscape, carousels portrait,
  one slide per page) but is only mentioned in passing. Users lose
  backgrounds or get clipped slides without guidance.
- **Files:** create `docs/printing.md`; link from `README.md`.
- **Acceptance checklist:**
  - [ ] Steps for enabling background graphics in common browsers
  - [ ] Deck vs carousel page setup, margins set to none
  - [ ] What to check in print preview before exporting a PDF
  - [ ] Tested against at least one deck and one carousel template
- **Difficulty:** Easy. **Skills:** documentation, browser printing.

## 6. Validator: heading-order check

- **Problem:** `tools/validate.py` checks structure and contrast but not
  heading order. A template with skipped heading levels would pass today.
- **Files:** `tools/validate.py`.
- **Acceptance checklist:**
  - [ ] Fails when a page has zero or multiple `h1` elements
  - [ ] Fails when heading levels skip (for example `h2` then `h4`)
  - [ ] Stdlib only; existing templates still pass
  - [ ] Error messages name the file and the offending headings
- **Difficulty:** Medium. **Skills:** Python, HTML parsing.

## 7. Validator: image alt-text check

- **Problem:** Contributors may add `<img>` elements. Nothing currently
  enforces alt text, so an inaccessible template could merge.
- **Files:** `tools/validate.py`.
- **Acceptance checklist:**
  - [ ] Fails when an `<img>` lacks an `alt` attribute
  - [ ] Allows empty `alt=""` only with `aria-hidden="true"` or
        `role="presentation"`
  - [ ] Stdlib only; existing files still pass
- **Difficulty:** Easy. **Skills:** Python, accessibility basics.

## 8. FAQ / objection-handling slide component

- **Problem:** Proposal and sales decks repeatedly need a slide that
  answers the three objections every buyer raises. No component covers it.
- **Files:** create `components/faq-slide.html`; add it to
  `components/index.html`.
- **Acceptance checklist:**
  - [ ] Three question/answer pairs with real heading structure
  - [ ] Fictional sample questions, labelled
  - [ ] Readable at 16:9 and on narrow screens; validator passes
- **Difficulty:** Easy. **Skills:** HTML, CSS, copywriting.

## 9. Team slide component without stock faces

- **Problem:** Team slides usually rely on headshot photos users may not
  have rights or consent for. An initials-based team component gives a
  dignified default.
- **Files:** create `components/team-slide.html`; add it to
  `components/index.html`.
- **Acceptance checklist:**
  - [ ] Three to four fictional people: initials disc, name, role, one-line
        proof point
  - [ ] No photos, no external assets; sample labelling visible
  - [ ] Grid collapses cleanly on narrow screens; validator passes
- **Difficulty:** Easy. **Skills:** HTML, CSS.

## 10. Myth vs fact carousel template

- **Problem:** Educational creators commonly post myth-versus-fact
  carousels; the kit has tips and case-study formats but not this one.
- **Files:** create `templates/carousels/myth-vs-fact/index.html` and
  `metadata.json`; add a gallery card in `index.html`.
- **Acceptance checklist:**
  - [ ] 5 to 6 slides at 4:5, distinct art direction from existing
        carousels (not a recolour)
  - [ ] Myth and fact labelled in text, sample topic clearly fictional or
        general knowledge with sources noted in the PR
  - [ ] Metadata validates; contrast pairs at least 4.5:1
  - [ ] Print stylesheet, one slide per portrait page
- **Difficulty:** Medium. **Skills:** design, HTML, CSS.

## 11. Nonprofit / social-impact pitch deck template

- **Problem:** The three decks serve startups, SaaS and agencies. Nonprofits
  pitching funders need problem, intervention, outcomes and funding-use
  slides with a calmer art direction.
- **Files:** create `templates/pitch-decks/nonprofit-impact/index.html` and
  `metadata.json`; add a gallery card in `index.html`.
- **Acceptance checklist:**
  - [ ] 6 slides at 16:9 including outcomes with baseline and period
        stated, and a funding-use breakdown
  - [ ] Fictional organisation and figures, labelled as sample
  - [ ] Metadata validates; contrast pairs at least 4.5:1
  - [ ] Print stylesheet, one slide per landscape page
- **Difficulty:** Medium. **Skills:** design, HTML, CSS.

## 12. Accessibility audit of the components index

- **Problem:** `components/index.html` previews snippets in iframes. Frame
  titles exist, but heights, heading order and keyboard flow have never
  been audited end to end.
- **Files:** `components/index.html`; findings may touch
  `components/*.html`.
- **Acceptance checklist:**
  - [ ] Tab through the page: focus order and visible focus recorded
  - [ ] Every iframe has a descriptive title; no clipped component content
        at desktop and mobile widths
  - [ ] Fixes applied, or follow-up issues filed with specifics
  - [ ] Audit notes summarised in the PR description
- **Difficulty:** Medium. **Skills:** accessibility testing, HTML.
