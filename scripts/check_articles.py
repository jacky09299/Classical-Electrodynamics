"""Check the public article collection before building."""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "hooks"))
from article_catalog import CATALOG_NAME, ArticleCatalog
from prerequisite_graph import PrerequisiteGraph, parse_frontmatter

REFERENCES = re.compile(r"^## +(?:參考文獻|References)[ \t]*\n([\s\S]*?)(?=^## +|\Z)", re.M)


def check(root):
    metadata = {}
    for path in sorted((root / "docs" / "articles").glob("**/*.md")):
        uri = path.relative_to(root / "docs").as_posix()
        if path.parent.name != "articles" or uri.count("/") != 1:
            raise ValueError(f"{uri}: place articles directly under docs/articles/")
        meta, body = parse_frontmatter(path)
        titles = re.findall(r"^# +(.+)$", body, flags=re.M)
        if not meta or titles != [meta.get("title")]:
            raise ValueError(f"{uri}: expected one title matching title metadata")
        references = REFERENCES.search(body)
        if not references or not references[1].strip():
            raise ValueError(f"{uri}: a non-empty reference list is required")
        metadata[uri] = meta
    ArticleCatalog(root / "data" / CATALOG_NAME, metadata)
    PrerequisiteGraph(root / "data" / "planned_articles.yml", metadata)
    return len(metadata)


if __name__ == "__main__":
    try:
        print(f"Validated {check(ROOT)} article(s).")
    except (OSError, ValueError, yaml.YAMLError) as error:
        sys.exit(str(error))
