#!/usr/bin/env python3
"""PitchKit Open validator. Stdlib only, no network.

Checks:
  1. Required files and folder structure exist.
  2. Every metadata.json satisfies schema/template-metadata.schema.json
     (the subset of JSON Schema this project uses).
  3. No external URLs or hotlinks in HTML/CSS.
  4. HTML basics: doctype, lang, title, single h1, heading order,
     img alt attributes, iframe titles, unique ids, internal links resolve.
  5. Every contrast ratio in palettes/palettes.json and metadata files
     recomputes correctly from its hex pair (WCAG 2.x luminance).
  6. Templates label their sample data and carry print rules.

Usage: python3 tools/validate.py [repo-root]
Exits 0 when everything passes, 1 otherwise.
"""

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent

errors = []
checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        errors.append(message)
    return condition


# ---------------------------------------------------------------- contrast

def _luminance(hex_colour):
    h = hex_colour.lstrip("#")
    channels = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]

    def linear(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (linear(c) for c in channels)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(foreground, background):
    lum_fg, lum_bg = _luminance(foreground), _luminance(background)
    lighter, darker = max(lum_fg, lum_bg), min(lum_fg, lum_bg)
    return (lighter + 0.05) / (darker + 0.05)


HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")


def check_contrast_pair(pair, where):
    fg, bg, claimed = pair.get("foreground"), pair.get("background"), pair.get("ratio")
    if not check(isinstance(fg, str) and HEX_RE.match(fg or ""), f"{where}: bad foreground hex {fg!r}"):
        return
    if not check(isinstance(bg, str) and HEX_RE.match(bg or ""), f"{where}: bad background hex {bg!r}"):
        return
    if not check(isinstance(claimed, (int, float)), f"{where}: ratio is not a number: {claimed!r}"):
        return
    actual = contrast_ratio(fg, bg)
    check(abs(actual - claimed) <= 0.011,
          f"{where}: claimed ratio {claimed} for {fg} on {bg}, recomputed {actual:.2f}")
    check(actual >= 4.5,
          f"{where}: {fg} on {bg} is {actual:.2f}:1, below the 4.5:1 AA floor for text")


# ------------------------------------------------------- mini schema check

def validate_against_schema(value, schema, where):
    """Supports the JSON Schema subset used by this project's schema:
    type, required, properties, additionalProperties, items, enum, const,
    pattern, minLength, minimum, minItems."""
    expected = schema.get("type")
    if expected == "object":
        if not check(isinstance(value, dict), f"{where}: expected object"):
            return
        for key in schema.get("required", []):
            check(key in value, f"{where}: missing required field '{key}'")
        properties = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            for key in value:
                check(key in properties, f"{where}: unexpected field '{key}'")
        for key, subschema in properties.items():
            if key in value:
                validate_against_schema(value[key], subschema, f"{where}.{key}")
    elif expected == "array":
        if not check(isinstance(value, list), f"{where}: expected array"):
            return
        if "minItems" in schema:
            check(len(value) >= schema["minItems"],
                  f"{where}: needs at least {schema['minItems']} item(s)")
        for index, item in enumerate(value):
            if "items" in schema:
                validate_against_schema(item, schema["items"], f"{where}[{index}]")
    elif expected == "string":
        if not check(isinstance(value, str), f"{where}: expected string"):
            return
        if "minLength" in schema:
            check(len(value) >= schema["minLength"],
                  f"{where}: shorter than {schema['minLength']} characters")
        if "pattern" in schema:
            check(re.match(schema["pattern"], value) is not None,
                  f"{where}: {value!r} does not match pattern {schema['pattern']}")
    elif expected == "boolean":
        check(isinstance(value, bool), f"{where}: expected boolean")
    elif expected == "integer":
        check(isinstance(value, int) and not isinstance(value, bool),
              f"{where}: expected integer")
    elif expected == "number":
        check(isinstance(value, (int, float)) and not isinstance(value, bool),
              f"{where}: expected number")
    if "enum" in schema:
        check(value in schema["enum"], f"{where}: {value!r} not in {schema['enum']}")
    if "const" in schema:
        check(value == schema["const"], f"{where}: must be {schema['const']!r}, got {value!r}")
    if "minimum" in schema and isinstance(value, (int, float)):
        check(value >= schema["minimum"], f"{where}: {value} below minimum {schema['minimum']}")


# ---------------------------------------------------------------- structure

REQUIRED_FILES = [
    "README.md", "LICENSE", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md",
    "index.html",
    "assets/css/tokens.css", "assets/css/slides.css",
    "components/index.html", "components/kpi-card.html",
    "components/pricing-table.html", "components/testimonial.html",
    "components/roadmap.html", "components/comparison-table.html",
    "components/cta-slide.html", "components/metadata.json",
    "palettes/index.html", "palettes/palettes.json", "palettes/metadata.json",
    "schema/template-metadata.schema.json",
    "docs/labels.md", "docs/good-first-issues.md",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/template_proposal.yml",
    ".github/ISSUE_TEMPLATE/palette_proposal.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/PULL_REQUEST_TEMPLATE.md",
    "tools/validate.py",
]

TEMPLATE_DIRS = [
    ("templates/pitch-decks/fintech-product", "pitch-deck"),
    ("templates/pitch-decks/saas-metrics", "pitch-deck"),
    ("templates/pitch-decks/agency-proposal", "pitch-deck"),
    ("templates/carousels/educational-tips", "social-carousel"),
    ("templates/carousels/product-launch", "social-carousel"),
    ("templates/carousels/case-study", "social-carousel"),
]

for rel in REQUIRED_FILES:
    check((ROOT / rel).is_file(), f"missing required file: {rel}")
for rel, _category in TEMPLATE_DIRS:
    check((ROOT / rel / "index.html").is_file(), f"missing template: {rel}/index.html")
    check((ROOT / rel / "metadata.json").is_file(), f"missing metadata: {rel}/metadata.json")

licence = (ROOT / "LICENSE").read_text(encoding="utf-8") if (ROOT / "LICENSE").is_file() else ""
check("MIT License" in licence, "LICENSE does not contain the MIT licence text")
check("Nishchay Gupta" in licence, "LICENSE does not name the copyright holder")

# ----------------------------------------------------------------- metadata

schema_path = ROOT / "schema/template-metadata.schema.json"
schema = json.loads(schema_path.read_text(encoding="utf-8")) if schema_path.is_file() else {}

metadata_files = [ROOT / rel / "metadata.json" for rel, _ in TEMPLATE_DIRS]
metadata_files += [ROOT / "components/metadata.json", ROOT / "palettes/metadata.json"]
category_by_dir = {rel: cat for rel, cat in TEMPLATE_DIRS}
category_by_dir["components"] = "component"
category_by_dir["palettes"] = "palette"

for path in metadata_files:
    if not path.is_file():
        continue
    rel = path.relative_to(ROOT)
    try:
        metadata = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        check(False, f"{rel}: invalid JSON: {exc}")
        continue
    validate_against_schema(metadata, schema, str(rel))
    check(metadata.get("slug") == path.parent.name,
          f"{rel}: slug {metadata.get('slug')!r} does not match folder {path.parent.name!r}")
    expected_category = category_by_dir.get(str(path.parent.relative_to(ROOT)))
    if expected_category:
        check(metadata.get("category") == expected_category,
              f"{rel}: category {metadata.get('category')!r}, expected {expected_category!r}")
    preview = metadata.get("preview", {}).get("path", "")
    check((path.parent / preview).is_file(),
          f"{rel}: preview path {preview!r} does not exist")
    for pair in metadata.get("accessibility", {}).get("contrastPairs", []):
        check_contrast_pair(pair, f"{rel} contrast pair")

# ----------------------------------------------------------------- palettes

palettes_path = ROOT / "palettes/palettes.json"
palette_count = pair_count = 0
if palettes_path.is_file():
    try:
        palette_data = json.loads(palettes_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        palette_data = {}
        check(False, f"palettes/palettes.json: invalid JSON: {exc}")
    palettes_html = ""
    if (ROOT / "palettes/index.html").is_file():
        palettes_html = (ROOT / "palettes/index.html").read_text(encoding="utf-8")
    for palette in palette_data.get("palettes", []):
        palette_count += 1
        name = palette.get("name", "?")
        check(bool(palette.get("usage")), f"palette {name}: missing usage notes")
        for colour in palette.get("colors", []):
            hex_value = colour.get("hex", "")
            check(bool(HEX_RE.match(hex_value)), f"palette {name}: bad hex {hex_value!r}")
            check(hex_value.upper() in palettes_html.upper(),
                  f"palette {name}: {hex_value} not shown in palettes/index.html")
        for pair in palette.get("contrastPairs", []):
            pair_count += 1
            check_contrast_pair(pair, f"palette {name}")
            actual = contrast_ratio(pair["foreground"], pair["background"])
            check(pair.get("wcagAA") == (actual >= 4.5),
                  f"palette {name}: wcagAA flag wrong for {pair['foreground']} on {pair['background']}")
            check(pair.get("wcagAAA") == (actual >= 7.0),
                  f"palette {name}: wcagAAA flag wrong for {pair['foreground']} on {pair['background']}")
    check(palette_count >= 6, f"expected at least 6 palettes, found {palette_count}")

# ------------------------------------------------------------- HTML and CSS

EXTERNAL_RE = re.compile(
    r"https?://|(?:src|href)\s*=\s*[\"']//|url\(\s*[\"']?(?:https?:)?//|@import",
    re.IGNORECASE,
)


class PageAudit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.headings = []
        self.ids = []
        self.links = []
        self.images_without_alt = 0
        self.unmarked_empty_alt = 0
        self.iframes_without_title = 0
        self.has_title = False
        self._in_title = False
        self.lang = None

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "html":
            self.lang = attr.get("lang")
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.headings.append(int(tag[1]))
        elif tag == "title":
            self._in_title = True
        elif tag == "img":
            if "alt" not in attr:
                self.images_without_alt += 1
            elif not (attr["alt"] or "").strip():
                hidden = (attr.get("aria-hidden") or "").strip().lower() == "true"
                presentation = (attr.get("role") or "").strip().lower() == "presentation"
                if not (hidden or presentation):
                    self.unmarked_empty_alt += 1
        elif tag == "iframe" and not attr.get("title"):
            self.iframes_without_title += 1
        if "id" in attr:
            self.ids.append(attr["id"])
        for key in ("href", "src"):
            if key in attr:
                self.links.append(attr[key])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title and data.strip():
            self.has_title = True


html_files = sorted(ROOT.rglob("*.html"))
css_files = sorted(ROOT.rglob("*.css"))
check(len(html_files) >= 15, f"expected at least 15 HTML files, found {len(html_files)}")

for path in html_files + css_files:
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT)
    match = EXTERNAL_RE.search(text)
    check(match is None,
          f"{rel}: external reference found ({match.group(0)!r}); templates must be self-contained"
          if match else "")

for path in css_files:
    text = path.read_text(encoding="utf-8")
    check(text.count("{") == text.count("}"),
          f"{path.relative_to(ROOT)}: unbalanced CSS braces")

for path in html_files:
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    check(text.lstrip().lower().startswith("<!doctype html>"), f"{rel}: missing doctype")
    audit = PageAudit()
    audit.feed(text)
    check(audit.lang == "en", f"{rel}: <html> lang is {audit.lang!r}, expected 'en'")
    check(audit.has_title, f"{rel}: missing or empty <title>")
    check(audit.headings.count(1) == 1,
          f"{rel}: expected exactly one h1, found {audit.headings.count(1)}")
    previous = 0
    for level in audit.headings:
        check(level <= previous + 1,
              f"{rel}: heading order skips from h{previous} to h{level}")
        previous = level
    check(audit.images_without_alt == 0,
          f"{rel}: {audit.images_without_alt} <img> element(s) without alt")
    check(audit.unmarked_empty_alt == 0,
          f'{rel}: {audit.unmarked_empty_alt} <img> element(s) with empty alt '
          'need aria-hidden="true" or role="presentation"')
    check(audit.iframes_without_title == 0,
          f"{rel}: {audit.iframes_without_title} <iframe> element(s) without title")
    check(len(audit.ids) == len(set(audit.ids)), f"{rel}: duplicate id attributes")
    for link in audit.links:
        if link.startswith(("#", "mailto:", "tel:", "data:")):
            continue
        target = link.split("#")[0].split("?")[0]
        if not target:
            continue
        check((path.parent / target).exists(),
              f"{rel}: internal link does not resolve: {link}")

# ------------------------------------------------------ template labelling

for rel, _category in TEMPLATE_DIRS:
    path = ROOT / rel / "index.html"
    if not path.is_file():
        continue
    text = path.read_text(encoding="utf-8")
    check("sample" in text.lower(), f"{rel}/index.html: sample data is not labelled")
    check("@page" in text, f"{rel}/index.html: missing @page print rule")
    check("assets/css/tokens.css" in text, f"{rel}/index.html: does not link shared tokens")

slides_css = ""
if (ROOT / "assets/css/slides.css").is_file():
    slides_css = (ROOT / "assets/css/slides.css").read_text(encoding="utf-8")
check("@media print" in slides_css, "assets/css/slides.css: missing print stylesheet")

tokens_css = ""
if (ROOT / "assets/css/tokens.css").is_file():
    tokens_css = (ROOT / "assets/css/tokens.css").read_text(encoding="utf-8")
check(":focus-visible" in tokens_css, "assets/css/tokens.css: missing focus-visible styles")
check("prefers-reduced-motion" in tokens_css,
      "assets/css/tokens.css: missing prefers-reduced-motion support")

# ------------------------------------------------------------------- report

print(f"PitchKit Open validation: {checks} checks run")
print(f"  HTML files: {len(html_files)}, CSS files: {len(css_files)}")
print(f"  Templates: {len(TEMPLATE_DIRS)} (3 pitch decks, 3 carousels), "
      f"metadata files: {len(metadata_files)}")
print(f"  Palettes: {palette_count}, contrast pairs recomputed: {pair_count} "
      f"(plus metadata pairs)")
if errors:
    print(f"\nFAILED with {len(errors)} error(s):")
    for error in errors:
        print(f"  - {error}")
    sys.exit(1)
print("All checks passed.")
