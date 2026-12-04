# Contributing to PitchKit Open

Thank you for considering a contribution. PitchKit Open exists so founders,
freelancers and small teams can present well without buying a template pack
or shipping inaccessible slides. Contributions that make the kit more
useful, more accessible, or easier to learn from are welcome.

## Ways to contribute

- A new template variant for a defined use case (not a recolour of an
  existing one)
- A new accessible palette with measured contrast ratios and usage notes
- A new component snippet with responsive and print behaviour
- An accessibility fix: focus states, contrast, heading order, alt-text
  guidance, reduced motion
- Documentation: usage guides, customisation walkthroughs, translations
- Tooling: metadata validation, contrast checking, HTML validation,
  screenshot regression
- An example content pack using fictional companies and clearly labelled
  sample data

Not accepted: palette or template dumps with no use case, copied
Canva/Figma/client designs, logo or brand asset collections, README-only
self-promotion, link spam, or duplicate templates differing only by colour.

## Originality, rights and licence attestation

By submitting a contribution you attest that:

1. The work is your own original work, **or** you hold the rights needed to
   license it under the MIT licence, and you license it to this project
   under MIT.
2. It contains no client work, brand assets, stock assets, fonts, icons or
   images you do not have redistribution rights for.
3. Any sample companies, people, figures and quotes are fictional and
   labelled as sample, unless you have documented permission to publish
   real ones.

Set `licenseConfirmed: true` in your template's `metadata.json` only when
all three statements are true. The pull request template asks you to
confirm this again in writing.

## AI assistance disclosure

AI tools may be used to help draft code, copy or layouts, with these rules:

- Disclose AI assistance in the pull request description: which parts were
  AI-assisted and what you changed, checked or rewrote yourself.
- You remain the accountable author. You must be able to explain your
  change, respond to review, and fix problems in it.
- Do not submit AI-generated assets (images, illustrations, logos) as
  original human work. If an asset is AI-generated, say so, and only submit
  it if its licence terms allow MIT redistribution. When in doubt, draw it
  with CSS or inline SVG instead.
- Do not use AI to mass-produce near-duplicate templates or palettes.
  Volume without a use case will be closed.

## Template standards

- Plain HTML and CSS. No build step, no frameworks, no external requests:
  no webfonts, no CDN links, no hotlinked images. System font stacks,
  inline SVG and CSS shapes only.
- Link the shared tokens (`assets/css/tokens.css`) and slide system
  (`assets/css/slides.css`) where sensible; keep family art direction in
  the template's own style block.
- Semantic landmarks, one `h1`, headings in order, skip link, visible
  `:focus-visible` styles, `prefers-reduced-motion` respected.
- Text contrast at least 4.5:1 (WCAG AA) for every foreground/background
  pair, recorded in `metadata.json` with the computed ratio.
- Charts labelled in words; meaning never carried by colour alone.
- Responsive: slides grow vertically on narrow screens instead of
  clipping. Print: one slide per page (decks landscape, carousels
  portrait).
- Fictional sample data, labelled as sample on the slides.
- A `metadata.json` that satisfies `schema/template-metadata.schema.json`.

## Quality gates

Before opening a pull request:

```bash
python3 tools/validate.py
```

It must pass. It checks metadata fields, required structure, absence of
external URLs in HTML/CSS, internal link targets, and recomputes every
contrast claim from its hex pair.

Also check by eye: preview at desktop and mobile widths, tab through
interactive elements, and print-preview the template. Include a screenshot
or a short description of what you checked in the pull request.

## Review cadence

- Maintainer triage twice a week.
- First response target: 3 business days.
- Merge or request changes within 7 days for complete pull requests.
- Monthly release with contributor credits in the release notes.
- Stale incomplete pull requests are closed politely after a reminder,
  with a clear path to reopen.

Small, complete, well-described pull requests get reviewed fastest. If you
are unsure whether an idea fits, open a template or palette proposal issue
first and ask.
