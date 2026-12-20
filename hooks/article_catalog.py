"""Read the category definitions and article assignments used by MkDocs and CI."""

from dataclasses import dataclass
from pathlib import Path

import yaml

CATALOG_NAME = "article_categories.yml"
CATEGORY_FIELDS = {"category", "subcategory"}


@dataclass(frozen=True)
class Category:
    description: str
    articles: list[str]
    subcategories: dict[str, list[str]]


class ArticleCatalog:
    def __init__(self, path: Path, article_metadata: dict[str, dict]):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError(f"{path.name}: expected a mapping of category names")
        self.categories: dict[str, Category] = {}
        self.article_categories: dict[str, str] = {}

        def article_paths(slugs, category: str, location: str) -> list[str]:
            if not isinstance(slugs, list):
                raise ValueError(f"{path.name}: {location}: expected a list of article IDs")
            paths = []
            for slug in slugs:
                if not isinstance(slug, str):
                    raise ValueError(f"{path.name}: {location}: article IDs must be strings")
                uri = f"articles/{slug}.md"
                if uri not in article_metadata:
                    raise ValueError(f"{path.name}: {location}: unknown article '{slug}'")
                if uri in self.article_categories:
                    raise ValueError(f"{path.name}: article '{slug}' is assigned more than once")
                self.article_categories[uri] = category
                paths.append(uri)
            return paths

        for name, entry in data.items():
            if not isinstance(name, str) or not name.strip() or not isinstance(entry, dict):
                raise ValueError(f"{path.name}: expected a named category with a mapping")
            description = entry.get("description")
            if not isinstance(description, str) or not description.strip():
                raise ValueError(f"{path.name}: {name}: expected a non-empty description")
            articles = article_paths(entry.get("articles", []), name, name)
            groups = entry.get("subcategories", {})
            if not isinstance(groups, dict):
                raise ValueError(f"{path.name}: {name}: expected a mapping of subcategories")
            subcategories = {}
            for group, slugs in groups.items():
                if not isinstance(group, str) or not group.strip():
                    raise ValueError(f"{path.name}: {name}: expected a non-empty subcategory name")
                subcategories[group] = article_paths(slugs, name, f"{name} / {group}")
            self.categories[name] = Category(description, articles, subcategories)

        for uri, meta in article_metadata.items():
            if CATEGORY_FIELDS.intersection(meta):
                raise ValueError(f"{uri}: move category and subcategory to {path.name}")
            if uri not in self.article_categories:
                raise ValueError(f"{path.name}: missing assignment for '{uri}'")
