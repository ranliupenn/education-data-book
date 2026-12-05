"""Run from any directory: python3 scripts/check-project.py."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote, urlparse
import hashlib
import json
import re
import sys
import csv

root = Path(__file__).resolve().parents[1]
errors = []
manifest = json.loads((root / "data/manifest.json").read_text())
for entry in manifest:
    path = root / entry["file"]
    if not path.is_file():
        errors.append("Missing data: " + entry["file"])
    elif hashlib.sha256(path.read_bytes()).hexdigest() != entry["sha256"]:
        errors.append("Changed data checksum: " + entry["file"])

sources = [root / "index.qmd", root / "references.qmd"]
sources += sorted((root / "chapters").glob("*.qmd"))
sources += sorted((root / "appendices").glob("*.qmd"))
public_texts = sources + [root / "README.md", root / "data/README.md", root / "data/manifest.json"]
author_note_patterns = (
    r"\b(?:TODO|FIXME)\b",
    r"editorial-roadmap|prepublication-review|private-notes/",
    r"\bworking (?:book )?draft\b|\babout this draft\b",
    r"\bplanned addition\b|\bremaining documentation needs\b",
    r"\b(?:still being developed|remain in development|review remains in progress)\b",
    r"\bbefore (?:a public release|publishing the book)\b",
)
for path in public_texts:
    text = path.read_text()
    if any(re.search(pattern, text, re.I) for pattern in author_note_patterns):
        errors.append("Author-facing note in public material: " + str(path.relative_to(root)))
for path in sources:
    text = path.read_text()
    if text.count("```") % 2:
        errors.append("Unbalanced code fences: " + path.name)
    if "\u2014" in text:
        errors.append("Em dash in source: " + path.name)
    if re.search(r"(?:sc_key|census_api_key)\s*\(\s*['\"][^'\"]+['\"]", text):
        errors.append("Literal API credential: " + path.name)
    for line in text.splitlines():
        match = re.search(r'(?:read_csv|read_dta|read\.csv|read_excel)\s*\(\s*["\']([^"\']+)', line)
        if match and not (root / match[1]).is_file():
            errors.append("Missing input in " + path.name + ": " + match[1])
    for match in re.finditer(r'\]\(([^)]+\.qmd)(?:#[^)]*)?\)', text):
        if not (path.parent / match[1]).resolve().is_file():
            errors.append("Broken chapter link in " + path.name + ": " + match[1])

book = root / "_book"
private_names = {"editorial-roadmap.md", "validation.md", "source-map.csv", "migration.json",
                 "publishing.md", "prepublication-review.md", "link-review.md"}
for path in book.rglob("*"):
    if "private-notes" in path.parts or path.name in private_names:
        errors.append("Internal project record in website output: " + str(path.relative_to(book)))
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.images = []
        self.visible = []
        self.hidden_depth = 0
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag in ("script", "style"):
            self.hidden_depth += 1
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "img":
            self.images.append(values)
        for key in ("href", "src"):
            if values.get(key):
                self.links.append(values[key])
    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.hidden_depth:
            self.hidden_depth -= 1
    def handle_data(self, data):
        if not self.hidden_depth:
            self.visible.append(data)

pages = sorted(book.rglob("*.html")) if book.exists() else []
if not (book / "index.html").is_file():
    errors.append("Book output missing: render with Quarto first.")
for provider, suffix in (("pisa", "*.csv"), ("seda", "*.dta")):
    for path in (book / "data" / provider).glob(suffix):
        errors.append("Provider-controlled data in website output: " + str(path.relative_to(book)))
parsed_pages = {}
for path in pages:
    parser = Links()
    parser.feed(path.read_text(errors="replace"))
    if any(re.search(pattern, " ".join(parser.visible), re.I) for pattern in author_note_patterns):
        errors.append("Author-facing note in rendered page: " + str(path.relative_to(book)))
    parsed_pages[path.resolve()] = parser
    for item in parser.images:
        if "figure-html/" in item.get("src", "") and not item.get("alt", "").strip():
            errors.append("Missing figure alternative text in " + path.name)

# Public pages must not print source student or school identifiers with records.
source_ids = set()
student_source = root / "data/pisa/pisa-2015-selected.csv"
if student_source.is_file():
    with student_source.open(newline="") as f:
        for row in csv.DictReader(f):
            for key in ("cntstuid", "cntschid"):
                if row.get(key):
                    source_ids.add(row[key])

for path in pages:
    parser = parsed_pages[path.resolve()]
    tokens = set(re.findall(r"\b\d{8,9}\b", " ".join(parser.visible)))
    if tokens & source_ids:
        errors.append("Source student/school identifiers displayed in " + path.name)
    for link in parser.links:
        parsed = urlparse(link)
        if parsed.scheme or parsed.netloc:
            continue
        dest = path if not parsed.path else ((book / unquote(parsed.path.lstrip("/"))) if parsed.path.startswith("/") else (path.parent / unquote(parsed.path)))
        if not dest.exists():
            errors.append("Broken local output link in " + str(path.relative_to(book)) + ": " + link)
        elif parsed.fragment and dest.resolve() in parsed_pages:
            fragment = unquote(parsed.fragment)
            if fragment not in parsed_pages[dest.resolve()].ids:
                errors.append("Broken output anchor in " + str(path.relative_to(book)) + ": " + link)

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"Checked {len(sources)} Quarto sources, {len(manifest)} data files, and {len(pages)} HTML pages.")
