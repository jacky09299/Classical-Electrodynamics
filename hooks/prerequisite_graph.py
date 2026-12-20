"""Load and validate the prerequisite graph shared by MkDocs and the article checker."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

PREREQUISITES_HEADING = "## 2. Prerequisites"


@dataclass(frozen=True)
class Topic:
    title: str
    prerequisites: tuple[str, ...]
    optional_prerequisites: tuple[str, ...]
    src_uri: str | None
    learning_goal: str
    sources: tuple[tuple[str, str, str], ...]


def parse_frontmatter(path: Path) -> tuple[dict | None, str]:
    return split_frontmatter(path.read_text(encoding="utf-8"))


def split_frontmatter(text: str) -> tuple[dict | None, str]:
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    data = yaml.safe_load(text[4:end])
    return data if isinstance(data, dict) else None, text[end + 5 :]


def _topic_ids(meta: dict, field: str, source: str) -> tuple[str, ...]:
    value = meta.get(field, [] if field == "optional_prerequisites" else None)
    if not isinstance(value, list) or any(
        not isinstance(item, str) or not item.strip() for item in value
    ):
        raise ValueError(f"{source}: '{field}' must be a list of topic IDs (use [] if empty)")
    if len(set(value)) != len(value):
        raise ValueError(f"{source}: duplicate topic ID in '{field}'")
    return tuple(value)


def _topic(meta: dict, src_uri: str | None, source: str) -> Topic:
    if not isinstance(meta, dict) or not isinstance(meta.get("title"), str) or not meta["title"].strip():
        raise ValueError(f"{source}: expected a topic with a non-empty title")
    goal = meta.get("learning_goal", "")
    sources = meta.get("sources", [])
    if not isinstance(goal, str):
        raise ValueError(f"{source}: learning_goal must be text")
    if not isinstance(sources, list) or any(
        not isinstance(item, dict) or not isinstance(item.get("title"), str)
        or not isinstance(item.get("url"), str) or not item["url"].startswith("https://")
        or not isinstance(item.get("checked_on"), str)
        for item in sources
    ):
        raise ValueError(f"{source}: sources must have a title, HTTPS URL and check date")
    return Topic(
        meta["title"],
        _topic_ids(meta, "prerequisites", source),
        _topic_ids(meta, "optional_prerequisites", source),
        src_uri,
        goal,
        tuple((item["title"], item["url"], item["checked_on"]) for item in sources),
    )


class PrerequisiteGraph:
    def __init__(self, planned_path: Path, articles: dict[str, dict]):
        planned = yaml.safe_load(planned_path.read_text(encoding="utf-8"))
        if planned is None:
            planned = {}
        if not isinstance(planned, dict):
            raise ValueError(f"{planned_path.name}: expected a mapping of topic IDs")

        published = {Path(uri).stem: _topic(meta, uri, uri) for uri, meta in articles.items()}
        self.topics: dict[str, Topic] = {}
        for slug, meta in planned.items():
            if not isinstance(slug, str) or not slug.strip():
                raise ValueError(f"{planned_path.name}: expected a non-empty topic ID")
            if slug not in published:
                self.topics[slug] = _topic(meta, None, f"{planned_path.name}: {slug}")
        self.topics.update(published)

        for slug, topic in self.topics.items():
            for dependency in topic.prerequisites + topic.optional_prerequisites:
                if dependency not in self.topics:
                    raise ValueError(f"{slug}: unknown prerequisite '{dependency}'")
                if dependency == slug:
                    raise ValueError(f"{slug}: a topic cannot require itself")

        self._levels: dict[str, int] = {}
        for slug in self.topics:
            self._level(slug, [])

    def _level(self, slug: str, path: list[str]) -> int:
        if slug in path:
            cycle = " -> ".join(path[path.index(slug) :] + [slug])
            raise ValueError(f"Prerequisite cycle: {cycle}")
        if slug not in self._levels:
            path.append(slug)
            dependencies = self.topics[slug].prerequisites
            self._levels[slug] = 1 + max((self._level(dep, path) for dep in dependencies), default=0)
            path.pop()
        return self._levels[slug]

    def reading_stages(self, roots: tuple[str, ...]) -> list[list[str]]:
        stages: dict[int, list[str]] = {}
        seen: set[str] = set()

        def collect(slug: str) -> None:
            if slug in seen:
                return
            seen.add(slug)
            for dependency in self.topics[slug].prerequisites:
                collect(dependency)
            stages.setdefault(self._levels[slug], []).append(slug)

        for slug in roots:
            collect(slug)
        return [stages[level] for level in sorted(stages)]
