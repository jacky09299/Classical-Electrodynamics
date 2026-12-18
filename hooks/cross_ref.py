"""Generate article navigation and prerequisite guides from YAML metadata."""

from __future__ import annotations

import posixpath
import re
from pathlib import Path

import yaml
from mkdocs.exceptions import PluginError

from article_catalog import CATALOG_NAME, ArticleCatalog
from prerequisite_graph import PREREQUISITES_HEADING, PrerequisiteGraph, parse_frontmatter

_CATALOG: ArticleCatalog | None = None
_ARTICLE_TITLES: dict[str, str] = {}
_PREREQUISITES: PrerequisiteGraph | None = None
_CATALOG_INDEX = "classical-electrodynamics/index.md"
_CATALOG_HEADING = "## 主題分類"
_PREREQUISITES_RE = re.compile(rf"^{re.escape(PREREQUISITES_HEADING)}[ \t]*$", re.MULTILINE)


def _rel_link(from_uri: str, to_uri: str) -> str:
    from_dir = posixpath.dirname(from_uri) or "."
    return posixpath.relpath(to_uri, start=from_dir)


def _set_article_navigation(config, catalog: ArticleCatalog) -> None:
    groups = []
    for name, category in catalog.categories.items():
        children = list(category.articles)
        children.extend({group: articles} for group, articles in category.subcategories.items() if articles)
        if children:
            groups.append({name: children})

    for section in config["nav"]:
        if isinstance(section, dict) and "Classical Electrodynamics" in section:
            section["Classical Electrodynamics"] = [_CATALOG_INDEX, *groups]
            break


def on_files(files, config):
    """Load the article catalog and prerequisite graph before constructing navigation."""
    global _CATALOG, _PREREQUISITES, _ARTICLE_TITLES
    docs_dir = Path(config["docs_dir"])
    article_metadata = {}
    for f in files:
        if not f.is_documentation_page():
            continue
        src = f.src_uri
        if not src.startswith("articles/"):
            continue
        meta, _ = parse_frontmatter(docs_dir / src)
        if meta is None:
            raise PluginError(f"{src}: missing or invalid YAML frontmatter")
        article_metadata[src] = meta
    data_dir = Path(config.config_file_path).resolve().parent / "data"
    try:
        _CATALOG = ArticleCatalog(data_dir / CATALOG_NAME, article_metadata)
        _PREREQUISITES = PrerequisiteGraph(data_dir / "planned_articles.yml", article_metadata)
    except (ValueError, yaml.YAMLError, OSError) as exc:
        raise PluginError(str(exc)) from exc
    _ARTICLE_TITLES = {uri: meta["title"] for uri, meta in article_metadata.items()}
    _set_article_navigation(config, _CATALOG)
    return files


def _article_link(current_uri: str, uri: str) -> str:
    return f"[{_ARTICLE_TITLES[uri]}]({_rel_link(current_uri, uri)})"


def _render_catalog(catalog: ArticleCatalog, current_uri: str) -> str:
    lines = [_CATALOG_HEADING, ""]
    for number, (name, category) in enumerate(catalog.categories.items(), start=1):
        lines.append(f"{number}. **{name}** — {category.description}")
        lines.extend(f"    - {_article_link(current_uri, uri)}" for uri in category.articles)
        for group, articles in category.subcategories.items():
            if articles:
                lines.append(f"    - **{group}**")
                lines.extend(f"        - {_article_link(current_uri, uri)}" for uri in articles)
    return "\n".join(lines) + "\n"


def _render_related_articles(catalog: ArticleCatalog, current_uri: str) -> str:
    category = catalog.article_categories[current_uri]
    related = [
        uri for uri, group in catalog.article_categories.items()
        if uri != current_uri and group == category
    ]
    if not related:
        return ""

    lines = ["\n## Related Articles\n"]
    lines.extend(f"- {_article_link(current_uri, uri)}" for uri in sorted(related, key=_ARTICLE_TITLES.get))
    return "\n".join(lines) + "\n"


def _render_prerequisites(graph: PrerequisiteGraph, current_uri: str) -> str:
    current = graph.topics[Path(current_uri).stem]

    def label(slug: str) -> str:
        topic = graph.topics[slug]
        if topic.src_uri == current_uri:
            return f"本文（{topic.title}）"
        title = re.sub(r"([\\\[\]*_])", r"\\\1", topic.title)
        if topic.src_uri is None:
            return f"{title}（站內待撰寫，請先自學）"
        return f"[{title}]({_rel_link(current_uri, topic.src_uri)})"

    def tree(roots: tuple[str, ...]) -> list[str]:
        lines: list[str] = []
        expanded: set[str] = set()

        def add_branch(slug: str, indent: str) -> None:
            if graph.topics[slug].src_uri == current_uri:
                lines.append(f"{indent}- {label(slug)}")
                return
            dependencies = graph.topics[slug].prerequisites
            if slug in expanded and dependencies:
                lines.append(f"{indent}- {label(slug)}（先備分支同上）")
                return
            lines.append(f"{indent}- {label(slug)}")
            expanded.add(slug)
            for dependency in dependencies:
                add_branch(dependency, indent + "    ")

        for root in roots:
            add_branch(root, "")
        return lines

    lines = [PREREQUISITES_HEADING, ""]
    if current.prerequisites:
        lines.extend([
            "### 建議閱讀順序 { #prerequisite-reading-order }",
            "",
            "從第一階段開始。同階段主題可任選順序，學完後再進到下一階段。",
            "",
        ])
        for number, stage in enumerate(graph.reading_stages(current.prerequisites), start=1):
            lines.append(f"{number}. 第 {number} 階段")
            lines.extend(f"    - {label(slug)}" for slug in stage)
        lines.extend([
            "",
            "完成以上階段後，即可開始閱讀本文。",
            "",
            "### 先備知識樹 { #prerequisite-tree }",
            "",
            "每個主題下方的縮排項目須先學習。",
            "",
            *tree(current.prerequisites),
        ])
    else:
        lines.append("具備本站預設的微積分基礎即可開始閱讀本文。")
    if current.optional_prerequisites:
        lines.extend([
            "",
            "### 補充說明與應用的先備知識 { #optional-prerequisites }",
            "",
            *tree(current.optional_prerequisites),
        ])
    return "\n".join(lines) + "\n"


def on_page_markdown(markdown: str, page, config, files):
    """Inject category links, prerequisite guides, and related article lists."""
    src_uri = page.file.src_uri

    if _CATALOG is not None and src_uri == _CATALOG_INDEX:
        return markdown.replace(_CATALOG_HEADING, _render_catalog(_CATALOG, src_uri), 1)

    if _PREREQUISITES is not None and src_uri.startswith("articles/"):
        markdown = _PREREQUISITES_RE.sub(
            lambda _: _render_prerequisites(_PREREQUISITES, src_uri), markdown, count=1
        )

    if _CATALOG is not None and src_uri in _CATALOG.article_categories and "## Related Articles" not in markdown:
        markdown = markdown.rstrip() + "\n" + _render_related_articles(_CATALOG, src_uri)

    return markdown
