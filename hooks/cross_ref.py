"""Build the public catalog, dependency paths, and edition pages."""
from __future__ import annotations

from html import escape
import os
from pathlib import Path
import posixpath
import re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

import yaml
from mkdocs.exceptions import PluginError
from mkdocs.structure.files import File, InclusionLevel

from article_catalog import CATALOG_NAME, ArticleCatalog
from prerequisite_graph import PREREQUISITES_HEADING, PrerequisiteGraph, parse_frontmatter, split_frontmatter

CATALOG_INDEX = "classical-electrodynamics/index.md"
PRE_HEADING = re.compile(r"^## (?:2\. )?(?:Prerequisites|先備知識)[ \t]*$", re.M)
SECTION_HEADING = re.compile(r"^#{1,2} ", re.M)
HEADING = re.compile(r"^\s*<h1\b[^>]*>.*?</h1>", re.S)
TOPIC_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def relative(source, target):
    return posixpath.relpath(target, posixpath.dirname(source) or ".")


def yaml_data(path):
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def edition_uri(slug, version):
    return f"articles/{slug}--{version.lower()}.md"


def on_files(files, config):
    global catalog, graph, editions, article_sources, edition_pages, reports
    root = Path(config.config_file_path).resolve().parent
    data = root / "data"
    editions, article_sources, edition_pages = {}, {}, {}
    try:
        for file in list(files):
            if file.is_documentation_page() and file.src_uri.startswith("articles/"):
                slug = Path(file.src_uri).stem
                meta, _ = parse_frontmatter(Path(file.abs_src_path))
                if not meta or not TOPIC_ID.fullmatch(slug):
                    raise ValueError(f"{file.src_uri}: invalid article title metadata or topic ID")
                article_sources[file.src_uri] = meta
                file.inclusion = InclusionLevel.NOT_IN_NAV
        catalog = ArticleCatalog(data / CATALOG_NAME, article_sources)
        graph = PrerequisiteGraph(data / "planned_articles.yml", article_sources)
        publications = yaml_data(data / "publications.yml")
        reports = yaml_data(data / "errata.yml")
        slugs = {Path(uri).stem for uri in article_sources}
        if not isinstance(publications, dict) or publications.keys() - slugs:
            raise ValueError("publications.yml: expected records for known article IDs")
        if not isinstance(reports, dict) or reports.keys() - slugs:
            raise ValueError("errata.yml: expected records for known article IDs")
        for uri in article_sources:
            slug = Path(uri).stem
            record = publications.get(slug, {})
            items = record.get("editions", [{"version": "P1"}])
            if not items or [item.get("version") for item in items] != [
                f"P{number}" for number in range(1, len(items) + 1)
            ]:
                raise ValueError(f"{slug}: edition numbers must be sequential from P1")
            for item in items:
                if not isinstance(item.get("authors", []), list) or not all(
                    isinstance(name, str) and name.strip() for name in item.get("authors", [])
                ):
                    raise ValueError(f"{slug}: authors must be a list of names")
                if item.get("license") not in (None, "CC BY 4.0"):
                    raise ValueError(f"{slug}: unsupported article license")
            edition_records = []
            withdrawn = record.get("status") == "withdrawn"
            if withdrawn and not record.get("notice"):
                raise ValueError(f"{slug}: a withdrawal requires a public notice")
            for item in items:
                version = item["version"]
                alias = edition_uri(slug, version)
                snapshot = data / "editions" / slug / (version.lower() + ".md")
                body_path = snapshot if item != items[-1] else root / "docs" / uri
                if withdrawn:
                    content = f"# {article_sources[uri]['title']}\n"
                else:
                    content = body_path.read_text(encoding="utf-8")
                generated = File.generated(config, alias, content=content, inclusion=InclusionLevel.NOT_IN_NAV)
                files.append(generated)
                item = {**item, "url": generated.url}
                edition_records.append(item)
                edition_pages[alias] = (slug, item)
            editions[slug] = {**record, "editions": edition_records, "latest": edition_records[-1]}
            edition_pages[uri] = (slug, edition_records[-1])
            for report in reports.get(slug, []):
                if report.get("version") not in {item["version"] for item in items} or not all(
                    report.get(field) for field in ("date", "summary", "status")
                ):
                    raise ValueError(f"{slug}: errata require date, summary, status and a known edition")
                if report.get("url") and not re.fullmatch(
                    r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/issues/\d+", report["url"]
                ):
                    raise ValueError(f"{slug}: erratum URL must be a GitHub issue")
    except (KeyError, AttributeError, TypeError, ValueError, yaml.YAMLError, OSError) as exc:
        raise PluginError(str(exc)) from exc
    for file in list(files):
        parts = file.src_uri.split("/")
        if len(parts) > 2 and parts[0] == "media":
            if editions.get(parts[1], {}).get("status") == "withdrawn":
                files.remove(file)
    return files


def prerequisite_content(slug, source, heading, *, authored=False):
    current = graph.topics[slug]
    missing = set()

    def label(topic_id):
        topic = graph.topics[topic_id]
        title = re.sub(r"([\\\[\]*_])", r"\\\1", topic.title)
        if topic.src_uri:
            return f"[{title}]({relative(source, topic.src_uri)})"
        missing.add(topic_id)
        return f"[{title}](#topic-{topic_id})（待撰寫）"

    lines = [heading, ""] if heading else []
    if current.prerequisites:
        lines += ['<details markdown="1" id="prerequisite-reading-order">', "<summary>建議閱讀順序</summary>", "",
                  "從第一階段開始。同一階段的主題可任選順序。", ""]
        for number, stage in enumerate(graph.reading_stages(current.prerequisites), 1):
            lines.append(f"{number}. 第 {number} 階段")
            lines += [f"    - {label(topic)}" for topic in stage]
        lines += ["", "</details>", "", '<details markdown="1" id="prerequisite-tree">',
                  "<summary>先備知識樹</summary>", "", "縮排的主題須先學習。", ""]
        expanded = set()

        def branch(topic_id, indent):
            lines.append(f"{indent}- {label(topic_id)}")
            if topic_id not in expanded:
                expanded.add(topic_id)
                for dependency in graph.topics[topic_id].prerequisites:
                    branch(dependency, indent + "    ")

        for dependency in current.prerequisites:
            branch(dependency, "")
        lines += ["", "</details>"]
    elif not authored:
        lines.append("具備本站預設的微積分基礎即可閱讀本文。")
    if current.optional_prerequisites:
        lines += ["", '<details markdown="1" id="optional-prerequisites">',
                  "<summary>補充說明與應用的先備知識</summary>", ""]
        lines += [f"- {label(topic)}" for topic in current.optional_prerequisites]
        lines += ["", "</details>"]
    for topic_id in sorted(missing):
        topic = graph.topics[topic_id]
        lines += ["", f'<details markdown="1" id="topic-{topic_id}">',
                  f"<summary>{escape(topic.title)} · 站內待撰寫</summary>", "",
                  topic.learning_goal or "可先自學課本中與本主題同名的章節。", ""]
        if topic.sources:
            lines += [f'- <a href="{escape(url)}" target="_blank" rel="noopener">{escape(title)}</a> · 查核 {escape(checked)}'
                      for title, url, checked in topic.sources]
        else:
            lines.append("目前沒有經查核的免費教材連結。")
        lines += ["", "</details>"]
    if slug == "greens-first-identity" and heading == PREREQUISITES_HEADING:
        lines += ["", '<details markdown="1">', "<summary>依你熟悉的內容選擇起點</summary>", "",
                  "- 熟悉多變數微積分：先檢查是否能解釋散度定理的條件及外法向通量；若可以，直接讀定理。",
                  "- 從基礎靜電學切入：若對外法向或通量的積分寫法不熟，先讀 C¹ 邊界與通量，再核對散度定理。",
                  "", "[回到定理](#5-main-results) · [回到證明](#6-proofs-and-derivations)", "", "</details>"]
        lines += ["", '<details markdown="1">', "<summary>自我檢查　證明中對哪個向量場套用散度定理？</summary>",
                  "", r"對向量場 \(u\nabla v\) 套用散度定理；可在正文核對該向量場的散度與邊界通量。", "", "</details>"]
    return "\n".join(lines) + "\n"


def on_page_markdown(markdown, page, config, files):
    source = page.file.src_uri
    if source == "article-template.md":
        example = Path(config["docs_dir"], "assets", "manuscript.txt").read_text(encoding="utf-8").rstrip()
        _, body = split_frontmatter(example)
        rendered = re.sub(r"^#{1,4}(?= )", lambda match: "##" + match[0], body.lstrip(), flags=re.M)
        rendered = rendered.replace("](flux-plane.png)", "](assets/flux-plane.png)")
        preview = (
            '<section class="manuscript-example" markdown="1">\n\n'
            + rendered
            + '\n\n</section>\n\n<details markdown="1">\n<summary>查看 Markdown 原始稿</summary>\n\n'
            + "````markdown\n" + example + "\n````\n\n</details>"
        )
        return markdown.replace("<!-- manuscript-example -->", preview, 1)
    if source not in edition_pages:
        return markdown
    slug, _ = edition_pages[source]
    if editions[slug].get("status") == "withdrawn":
        return "# " + article_sources[f"articles/{slug}.md"]["title"] + "\n"
    if slug == "greens-first-identity":
        markdown = identity_display(markdown)
    heading = PRE_HEADING.search(markdown)
    if heading:
        following = SECTION_HEADING.search(markdown, heading.end())
        end = following.start() if following else len(markdown)
        authored = bool(markdown[heading.end():end].strip())
        if authored:
            guides = prerequisite_content(slug, source, "", authored=True).strip()
            if guides:
                return markdown[:end].rstrip() + "\n\n" + guides + "\n\n" + markdown[end:]
            return markdown
        return (markdown[:heading.start()] + prerequisite_content(slug, source, heading[0].rstrip())
                + "\n" + markdown[end:])
    return markdown.rstrip() + "\n\n" + prerequisite_content(slug, source, "## 先備知識")


def identity_display(markdown):
    """Adapt the two aligned displays in the theorem section to wide columns."""
    start = markdown.find("\n## 5. Main Results\n")
    end = markdown.find("\n## 6. Proofs and Derivations\n")
    if not 0 <= start < end:
        return markdown

    def formats(match):
        compact = match[1].replace(r"\\", " ").replace("&", "").replace(r"\quad", " ")
        return (
            '<div class="equation-compact" markdown="1">\n\n' + match[0] + "\n\n</div>\n\n"
            '<div class="equation-wide" markdown="1">\n\n' + "\\[\n" + compact + "\n\\]\n\n</div>"
        )

    section = re.sub(
        r"\\\[\n\\begin\{aligned\}\n(.*?)\n\\end\{aligned\}\n\\\]",
        formats, markdown[start:end], flags=re.S,
    )
    return markdown[:start] + section + markdown[end:]


def on_page_context(context, page, config, nav):
    source = page.file.src_uri
    repo = config["repo_url"].rstrip("/")
    contact = os.environ.get("PUBLICATION_CONTACT_EMAIL", "").strip()
    feedback = os.environ.get("PUBLICATION_FEEDBACK_URL", "").strip()
    if contact and not re.fullmatch(r"[^\s?@]+@[^\s?@]+\.[^\s?@]+", contact):
        raise PluginError("PUBLICATION_CONTACT_EMAIL needs a valid email address")
    if feedback and not feedback.startswith("https://"):
        raise PluginError("PUBLICATION_FEEDBACK_URL needs an HTTPS URL")
    if source == "contribution.md":
        context["intake"] = None
        if contact:
            compose = urlencode({"view": "cm", "fs": "1", "to": contact, "su": "教材投稿"})
            context["intake"] = f"https://mail.google.com/mail/?{compose}"
        context["contact_request"] = repo + "/issues/new?" + urlencode({
            "title": "詢問投稿聯絡方式",
            "body": "我想詢問教材投稿的私下聯絡方式。此處不附稿件或個人資料。",
        })
    if source == CATALOG_INDEX:
        context["catalog_groups"] = catalog.categories
        context["article_titles"] = {uri: meta["title"] for uri, meta in article_sources.items()}
    if source == "errata.md":
        context["errata_groups"] = [
            (Path(uri).stem, meta["title"], reports.get(Path(uri).stem, []))
            for uri, meta in article_sources.items()
        ]
    if source in edition_pages:
        slug, edition = edition_pages[source]
        uri = f"articles/{slug}.md"
        name = catalog.article_categories[uri]
        category = catalog.categories[name]
        version = edition["version"]
        body = HEADING.sub("", page.content, count=1)
        topic_field = os.environ.get("PUBLICATION_FEEDBACK_TOPIC_FIELD", "")
        edition_field = os.environ.get("PUBLICATION_FEEDBACK_EDITION_FIELD", "")
        feedback_target = feedback
        if feedback:
            address = urlsplit(feedback)
            params = dict(parse_qsl(address.query, keep_blank_values=True))
            for field, value in ((topic_field, slug), (edition_field, version)):
                if field:
                    if not re.fullmatch(r"entry\.\d+", field):
                        raise PluginError("Feedback prefill field names must look like entry.123")
                    params[field] = value
            feedback_target = urlunsplit(address._replace(query=urlencode(params)))
        context["paper"] = {
            "slug": slug,
            "category": name,
            "subcategory": next((group for group, articles in category.subcategories.items() if uri in articles), None),
            "edition": edition,
            "notice": editions[slug].get("notice"),
            "body": body,
            "edition_url": edition["url"],
            "versions": editions[slug]["editions"],
            "topic_url": page.file.url if source == uri else files_url(uri),
            "issues_url": repo + "/issues/new?" + urlencode({
                "title": f"[{slug} {version}] 勘誤",
                "body": f"文章：{slug}\n公開版次：{version}\n所在段落：\n觀察到的問題：\n",
            }),
            "feedback_url": feedback_target or ("mailto:" + contact + "?" + urlencode(
                {"subject": f"教材回饋 {slug} {version}"}) if contact else None),
        }


def files_url(uri):
    return uri.removesuffix(".md") + "/"
