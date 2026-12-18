"""Validate article paths, metadata, single-category assignment, and required sections."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "hooks"))
from article_catalog import CATALOG_NAME, ArticleCatalog
from prerequisite_graph import PREREQUISITES_HEADING, PrerequisiteGraph, parse_frontmatter

DOCS_DIR = Path(__file__).resolve().parent.parent / "docs"
DATA_DIR = DOCS_DIR.parent / "data"
COMMON_SECTIONS = (
    "## 1. Overview",
    PREREQUISITES_HEADING,
    "## 3. Definitions",
    "## 4. Assumptions",
    "## 5. Main Results",
    "## 6. Proofs and Derivations",
)
PHYSICS_ONLY_SECTIONS = (
    "## 7. Physical Interpretation",
    "## 8. Applications",
)
REFERENCES_HEADING = "## References"


def _section_body(body: str, heading: str) -> str:
    start = body.find(heading)
    if start == -1:
        return ""
    rest = body[start + len(heading) :]
    match = re.search(r"^##\s+", rest, flags=re.MULTILINE)
    return (rest[: match.start()] if match else rest).strip()


def main() -> int:
    errors: list[str] = []
    articles_dir = DOCS_DIR / "articles"
    article_metadata = {}
    checked = 0

    if articles_dir.exists():
        for md in sorted(articles_dir.rglob("*.md")):
            checked += 1
            rel = md.relative_to(DOCS_DIR.parent)
            if md.parent != articles_dir:
                errors.append(
                    f"{rel}: place articles directly under docs/articles/ and assign categories in data/{CATALOG_NAME}"
                )

            try:
                meta, body = parse_frontmatter(md)
            except yaml.YAMLError as exc:
                errors.append(f"{rel}: {exc}")
                continue
            if meta is None:
                errors.append(f"{rel}: missing or invalid YAML frontmatter")
                continue
            article_metadata[md.relative_to(DOCS_DIR).as_posix()] = meta

            headings = {line.rstrip() for line in body.splitlines()}
            required = COMMON_SECTIONS
            if headings.intersection(PHYSICS_ONLY_SECTIONS):
                required += PHYSICS_ONLY_SECTIONS
            required += (REFERENCES_HEADING,)
            for section in required:
                if section not in headings:
                    errors.append(f"{rel}: missing required section '{section}'")

            if REFERENCES_HEADING in headings and not _section_body(body, REFERENCES_HEADING):
                errors.append(f"{rel}: '{REFERENCES_HEADING}' must not be empty")

    if not errors:
        try:
            ArticleCatalog(DATA_DIR / CATALOG_NAME, article_metadata)
            PrerequisiteGraph(DATA_DIR / "planned_articles.yml", article_metadata)
        except (ValueError, yaml.YAMLError, OSError) as exc:
            errors.append(str(exc))

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"Validated {checked} article(s) successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
