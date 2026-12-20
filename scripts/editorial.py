"""Maintain private cases and validate publication changes locally."""
from __future__ import annotations

import argparse
import base64
from contextlib import closing
from datetime import date, datetime, timezone
from hashlib import sha256
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

import os

import markdown
from markdown.extensions.toc import slugify_unicode
import yaml
from mkdocs.config import load_config

from check_articles import ROOT, check
from prerequisite_graph import split_frontmatter

CASE = re.compile(r"[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+")
TOPIC = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
IMAGE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*\.(?:png|jpe?g|webp)", re.I)
IMAGE_TYPES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}
PUBLICATION_TIMEZONE = ZoneInfo("Asia/Taipei")
FIGURE = re.compile(r"(!\[[^\]\n]*\]\()(?:\./)?([A-Za-z0-9_.-]+)(?=[ )])")
EXTENSION_OPTIONS = {"pymdownx.arithmatex": {"generic": True}, "toc": {"slugify": slugify_unicode}}
EXTENSIONS = ["pymdownx.arithmatex", "pymdownx.superfences", "tables", "footnotes", "toc"]

SCHEMA = """
CREATE TABLE IF NOT EXISTS cases (
  id TEXT PRIMARY KEY, author TEXT NOT NULL, contact TEXT, state TEXT NOT NULL, received TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS versions (
  case_id TEXT NOT NULL REFERENCES cases(id), number INTEGER NOT NULL,
  source BLOB NOT NULL, digest TEXT NOT NULL, received TEXT NOT NULL,
  PRIMARY KEY (case_id, number)
);
CREATE TABLE IF NOT EXISTS figures (
  case_id TEXT NOT NULL, number INTEGER NOT NULL, name TEXT NOT NULL,
  content BLOB NOT NULL, PRIMARY KEY (case_id, number, name),
  FOREIGN KEY (case_id, number) REFERENCES versions(case_id, number)
);
CREATE TABLE IF NOT EXISTS assignments (
  case_id TEXT NOT NULL, number INTEGER NOT NULL, reviewer TEXT NOT NULL,
  due TEXT NOT NULL, recorded TEXT NOT NULL,
  PRIMARY KEY (case_id, number),
  FOREIGN KEY (case_id, number) REFERENCES versions(case_id, number)
);
CREATE TABLE IF NOT EXISTS reviews (
  case_id TEXT NOT NULL, number INTEGER NOT NULL, reviewer TEXT NOT NULL,
  decision TEXT NOT NULL, note TEXT NOT NULL, recorded TEXT NOT NULL,
  PRIMARY KEY (case_id, number),
  FOREIGN KEY (case_id, number) REFERENCES versions(case_id, number)
);
CREATE TABLE IF NOT EXISTS previews (
  case_id TEXT NOT NULL, number INTEGER NOT NULL, content BLOB NOT NULL,
  digest TEXT NOT NULL, recorded TEXT NOT NULL, PRIMARY KEY (case_id, number),
  FOREIGN KEY (case_id, number) REFERENCES versions(case_id, number)
);
CREATE TABLE IF NOT EXISTS pdf_previews (
  case_id TEXT NOT NULL, number INTEGER NOT NULL, content BLOB NOT NULL,
  digest TEXT NOT NULL, recorded TEXT NOT NULL, PRIMARY KEY (case_id, number),
  FOREIGN KEY (case_id, number) REFERENCES previews(case_id, number)
);
CREATE TABLE IF NOT EXISTS confirmations (
  case_id TEXT NOT NULL, number INTEGER NOT NULL, preview_digest TEXT NOT NULL,
  consent BLOB NOT NULL, rights BLOB NOT NULL, recorded TEXT NOT NULL,
  PRIMARY KEY (case_id, number),
  FOREIGN KEY (case_id, number) REFERENCES versions(case_id, number)
);
CREATE TABLE IF NOT EXISTS releases (
  case_id TEXT PRIMARY KEY, number INTEGER NOT NULL, topic TEXT NOT NULL,
  edition TEXT NOT NULL, url TEXT NOT NULL, recorded TEXT NOT NULL, UNIQUE (topic, edition),
  FOREIGN KEY (case_id, number) REFERENCES versions(case_id, number)
);
CREATE TABLE IF NOT EXISTS work_log (
  case_id TEXT NOT NULL REFERENCES cases(id), task TEXT NOT NULL,
  minutes INTEGER NOT NULL, recorded TEXT NOT NULL
);
"""


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def digest(content):
    return sha256(content).hexdigest()


def evidence(path):
    value = path.read_bytes()
    if not value.strip():
        raise ValueError(f"Empty file: {path.name}")
    return value


def init_archive(path):
    path = path.expanduser().resolve()
    if path.is_relative_to(ROOT):
        raise ValueError("Choose a private archive directory outside the publication workspace.")
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    if path.stat().st_mode & 0o077:
        raise ValueError("The archive directory must grant access to its owner only (mode 0700).")
    database = path / "cases.sqlite3"
    if database.is_symlink() or (database.exists() and database.stat().st_mode & 0o077):
        raise ValueError("The archive database must be a private regular file.")
    return database


def current(db, case, version=None, *, editable=True):
    record = db.execute("""
        SELECT versions.*, cases.state, cases.author, cases.received AS first_received
        FROM versions JOIN cases ON cases.id = versions.case_id
        WHERE case_id = ? ORDER BY number DESC LIMIT 1
    """, (case,)).fetchone()
    if not record:
        raise ValueError(f"Unknown case {case}")
    if editable and (record["state"] != "active" or (version is not None and record["number"] != version)):
        raise ValueError(f"Operation requires active case {case} v{record['number']}.")
    return record


class PreviewCheck(HTMLParser):
    """Restrict manuscript markup to content suitable for a private HTML attachment."""

    tags = set("h1 h2 h3 h4 h5 h6 section p div span ul ol li a em strong blockquote pre code "
               "table thead tbody tr td th caption img sup sub figure figcaption hr br details summary dl dt dd".split())
    attrs = {"class", "id", "title", "alt", "href", "src", "role", "style", "start", "width", "height"}

    def __init__(self, figures):
        super().__init__(convert_charrefs=True)
        self.figures = figures
        self.referenced = set()

    def handle_starttag(self, tag, attrs):
        if tag not in self.tags:
            raise ValueError(f"Unsupported markup in manuscript: {tag}")
        for key, value in attrs:
            if key not in self.attrs or (key == "style" and value not in {
                "text-align: left;", "text-align: center;", "text-align: right;",
            }):
                raise ValueError(f"Unsupported attribute in manuscript: {key}")
            if key == "href":
                parsed = urlsplit(value.strip())
                if not value.startswith("#") and not (parsed.scheme == "https" and parsed.netloc):
                    raise ValueError("Manuscript links must be HTTPS or point to a heading in the manuscript.")
            if key == "src":
                name = value.removeprefix("./")
                if tag != "img" or name not in self.figures:
                    raise ValueError(f"Image must be an attached file: {value}")
                self.referenced.add(name)


def manuscript_parts(content):
    source = content.decode("utf-8-sig").replace("\r\n", "\n")
    fields, text = split_frontmatter(source)
    if fields is None:
        if source.startswith("---\n"):
            raise ValueError("Use a YAML mapping between the opening and closing --- lines.")
        fields = {}
    for key in ("prerequisites", "optional_prerequisites"):
        if key not in fields:
            continue
        topics = fields[key]
        if not isinstance(topics, list) or any(not isinstance(topic, str) or not TOPIC.fullmatch(topic)
                                               for topic in topics):
            raise ValueError(f"{key} must contain a list of topic IDs.")
        if len(set(topics)) != len(topics):
            raise ValueError(f"{key} contains a duplicate topic ID.")
    return fields, text


def parse_manuscript(content, figures):
    _, text = manuscript_parts(content)
    if re.search(r"^\s*<[^>]+>", text, re.M):
        raise ValueError("Write the manuscript in Markdown and attach images using Markdown image links.")
    titles = re.findall(r"^# +(.+)$", text, re.M)
    if len(titles) != 1 or not titles[0].strip():
        raise ValueError("Use one level-one heading for the manuscript title.")
    html = markdown.markdown(text, extensions=EXTENSIONS, extension_configs=EXTENSION_OPTIONS)
    checker = PreviewCheck(figures)
    checker.feed(html)
    if checker.referenced != set(figures) or {name for _, name in FIGURE.findall(text)} != checker.referenced:
        raise ValueError("Reference every attachment with a direct Markdown image link.")
    return titles[0].strip(), html


def attachments(db, case, version):
    return {row["name"]: row["content"] for row in db.execute(
        "SELECT name, content FROM figures WHERE case_id=? AND number=?", (case, version)
    )}


def receive(db, args):
    content = evidence(args.source)
    images = {}
    for path in args.figure:
        name = path.name
        if not IMAGE.fullmatch(name) or name in images:
            raise ValueError(f"Invalid or repeated figure filename: {name}")
        value = evidence(path)
        header = value.startswith({
            ".png": b"\x89PNG\r\n\x1a\n", ".jpg": b"\xff\xd8\xff",
            ".jpeg": b"\xff\xd8\xff", ".webp": b"RIFF",
        }[path.suffix.lower()])
        if not header or (path.suffix.lower() == ".webp" and value[8:12] != b"WEBP"):
            raise ValueError(f"Figure contents do not match filename: {name}")
        images[name] = value
    parse_manuscript(content, images)
    if args.action == "receive":
        if not args.author.strip():
            raise ValueError("Author name is required.")
        db.execute("INSERT INTO cases VALUES (?, ?, ?, 'active', ?)",
                   (args.case, args.author.strip(), args.contact, now()))
        version = 1
    else:
        version = current(db, args.case)["number"] + 1
    db.execute("INSERT INTO versions VALUES (?, ?, ?, ?, ?)", (args.case, version, content, digest(content), now()))
    db.executemany("INSERT INTO figures VALUES (?, ?, ?, ?)",
                   [(args.case, version, name, value) for name, value in images.items()])
    print(f"{args.case} v{version} · {digest(content)}")


def assign(db, args):
    case = current(db, args.case, args.version)
    reviewer = args.reviewer.strip()
    if not reviewer or reviewer.casefold() == case["author"].casefold():
        raise ValueError("Assign an independent reviewer.")
    due = date.fromisoformat(args.due)
    db.execute("INSERT INTO assignments VALUES (?, ?, ?, ?, ?)",
               (args.case, args.version, reviewer, due.isoformat(), now()))


def review_packet(db, args):
    case = current(db, args.case, args.version)
    output = args.output.resolve()
    if output.is_relative_to(ROOT):
        raise ValueError("Save this private review packet outside the publication workspace.")
    previous = db.execute("SELECT source FROM versions WHERE case_id=? AND number=?",
                          (args.case, args.version - 1)).fetchone()
    images = attachments(db, args.case, args.version)
    output.mkdir(mode=0o700)
    (output / "manuscript.md").write_bytes(case["source"])
    for name, content in images.items():
        (output / name).write_bytes(content)
    info = [f"{args.case} v{args.version}", f"Author: {case['author']}", f"Source SHA-256: {case['digest']}"]
    info.extend(f"{name}: {digest(content)}" for name, content in images.items())
    (output / "manifest.txt").write_text("\n".join(info) + "\n", encoding="utf-8")
    if previous:
        from difflib import unified_diff
        difference = unified_diff(previous["source"].decode().splitlines(keepends=True),
                                  case["source"].decode().splitlines(keepends=True),
                                  fromfile=f"v{args.version - 1}", tofile=f"v{args.version}")
        (output / "revision.diff").write_text("".join(difference), encoding="utf-8")


def record_review(db, args):
    case = current(db, args.case, args.version)
    if not args.reviewer.strip() or args.reviewer.strip().casefold() == case["author"].casefold():
        raise ValueError("Record an independent reviewer.")
    assignment = db.execute("SELECT reviewer FROM assignments WHERE case_id=? AND number=?",
                            (args.case, args.version)).fetchone()
    if assignment and assignment["reviewer"] != args.reviewer.strip():
        raise ValueError("Record the assigned reviewer's decision.")
    db.execute("INSERT INTO reviews VALUES (?, ?, ?, ?, ?, ?)", (
        args.case, args.version, args.reviewer.strip(), args.decision, evidence(args.notes).decode("utf-8"), now(),
    ))


def preview(db, args):
    case = current(db, args.case, args.version)
    if args.output.resolve().is_relative_to(ROOT):
        raise ValueError("Save private previews outside the publication workspace.")
    images = attachments(db, args.case, args.version)
    title, html = parse_manuscript(case["source"], images)
    for name, data in images.items():
        encoded = base64.b64encode(data).decode("ascii")
        mime = IMAGE_TYPES[Path(name).suffix.lower()]
        html = re.sub(r'(?<=src=")(?:\./)?' + re.escape(name) + '"',
                      f'data:{mime};base64,{encoded}"', html)
    css = (ROOT / "docs/assets/journal.css").read_text(encoding="utf-8")
    math = (ROOT / "docs/javascripts/mathjax.js").read_text(encoding="utf-8")
    engine = base64.b64encode((ROOT / "docs/assets/mathjax-tex-svg.js").read_bytes()).decode("ascii")
    paper_body = re.sub(r"^\s*<h1\b[^>]*>.*?</h1>", "", html, count=1, flags=re.S)
    affiliation = escape(case["author"])
    marker = preview_marker(case, args.case, args.version)
    content = f"""<!doctype html>
<html lang="zh-Hant"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline' data:; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
<title>{marker} · {escape(title)}</title><style>{css}</style><script>{math}</script>
<script defer src="data:text/javascript;base64,{engine}"></script>
<main class="frame"><article>
<header class="paper-heading"><p class="context">私下校樣 · {args.case} v{args.version}</p>
<h1>{escape(title)}</h1><p class="byline">{affiliation}</p>
<p>預定授權 CC BY 4.0，第三方圖表依各自權利標示。</p>
</header><div class="prose paper-body">{paper_body}</div></article></main></html>
""".encode("utf-8")
    recorded = db.execute("SELECT digest FROM previews WHERE case_id=? AND number=?",
                          (args.case, args.version)).fetchone()
    if recorded and recorded["digest"] != digest(content):
        raise ValueError("The approved preview must remain reproducible. Use export-preview or record a revised manuscript.")
    if not recorded:
        db.execute("INSERT INTO previews VALUES (?, ?, ?, ?, ?)",
                   (args.case, args.version, content, digest(content), now()))
    with args.output.open("xb") as output:
        output.write(content)
    print(f"{args.case} v{args.version} · {digest(content)}")


def preview_marker(case, case_id, version):
    return f"{case_id} v{version} [{case['digest']}]"


def record_pdf(db, args):
    case = current(db, args.case, args.version)
    if db.execute("SELECT 1 FROM confirmations WHERE case_id=? AND number=?",
                  (args.case, args.version)).fetchone():
        raise ValueError("The author has already confirmed the recorded preview.")
    content = evidence(args.file)
    if not content.startswith(b"%PDF-"):
        raise ValueError("Choose the locally printed PDF for this preview.")
    pdfinfo = shutil.which("pdfinfo")
    if not pdfinfo:
        raise ValueError("PDF registration requires pdfinfo to verify the printed preview's version.")
    try:
        info = subprocess.run([pdfinfo, "-"], input=content, check=True, capture_output=True).stdout
    except subprocess.CalledProcessError as error:
        raise ValueError("Unable to read the PDF metadata.") from error
    title = next((line[6:].strip() for line in info.decode(errors="replace").splitlines()
                  if line.startswith("Title:")), "")
    if not title.startswith(preview_marker(case, args.case, args.version) + " · "):
        raise ValueError("The PDF title does not identify this case, version and manuscript checksum.")
    db.execute("INSERT INTO pdf_previews VALUES (?, ?, ?, ?, ?)",
               (args.case, args.version, content, digest(content), now()))
    print(f"{args.case} v{args.version} · {digest(content)}")


def confirmation(db, args):
    current(db, args.case, args.version)
    approved = db.execute("SELECT decision FROM reviews WHERE case_id=? AND number=?",
                          (args.case, args.version)).fetchone()
    table = "pdf_previews" if args.format == "pdf" else "previews"
    artifact = db.execute(f"SELECT digest FROM {table} WHERE case_id=? AND number=?",
                          (args.case, args.version)).fetchone()
    if not approved or approved["decision"] != "approve" or not artifact:
        raise ValueError("Record approval and the exact preview for this version first.")
    db.execute("INSERT INTO confirmations VALUES (?, ?, ?, ?, ?, ?)", (
        args.case, args.version, artifact["digest"], evidence(args.reply), evidence(args.rights), now(),
    ))


def change_case_status(db, args):
    case = current(db, args.case, editable=False)
    states = {"pause": ("active", "paused"), "resume": ("paused", "active"),
              "withdraw": (("active", "paused"), "withdrawn")}
    allowed, target = states[args.action]
    if case["state"] not in ((allowed,) if isinstance(allowed, str) else allowed):
        raise ValueError(f"Cannot change a case in state {case['state']}.")
    db.execute("UPDATE cases SET state=? WHERE id=?", (target, args.case))


def install(updates):
    """Apply checked files and restore originals if a local write fails."""
    originals = {path: path.read_bytes() if path.exists() else None for path in updates}

    def replace(path, content):
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            temporary = Path(stream.name)
            try:
                stream.write(content)
                stream.flush()
                temporary.chmod(0o644)
                temporary.replace(path)
            finally:
                temporary.unlink(missing_ok=True)

    applied = []
    try:
        for path, content in updates.items():
            replace(path, content)
            applied.append(path)
    except BaseException:
        for path in reversed(applied):
            if originals[path] is None:
                path.unlink(missing_ok=True)
            else:
                replace(path, originals[path])
        raise


def validate_updates(updates):
    with tempfile.TemporaryDirectory(prefix="publication-check-") as directory:
        staged = Path(directory)
        for name in ("data", "docs", "hooks", "theme"):
            shutil.copytree(ROOT / name, staged / name, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy2(ROOT / "mkdocs.yml", staged)
        for path, data in updates.items():
            destination = staged / path.relative_to(ROOT)
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(data)
        check(staged)
        subprocess.run([sys.executable, "-m", "mkdocs", "build", "--strict"], cwd=staged, check=True)


def load_yaml(path):
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def yaml_bytes(data):
    return yaml.safe_dump(data, allow_unicode=True, sort_keys=False).encode()


def publish(db, args):
    case = current(db, args.case, args.version)
    review = db.execute("SELECT * FROM reviews WHERE case_id=? AND number=?", (args.case, args.version)).fetchone()
    confirmed = db.execute("""
        SELECT 1 FROM confirmations AS c
        LEFT JOIN previews AS html USING(case_id, number)
        LEFT JOIN pdf_previews AS pdf USING(case_id, number)
        WHERE c.case_id=? AND c.number=? AND c.preview_digest IN (html.digest, pdf.digest)
    """, (args.case, args.version)).fetchone()
    if not review or review["decision"] != "approve" or not confirmed:
        raise ValueError("Release requires same-version scholarly approval and author confirmation.")
    if not TOPIC.fullmatch(args.topic):
        raise ValueError("Use a lowercase topic identifier with hyphens.")
    data = ROOT / "data"
    publication_file = data / "publications.yml"
    catalog_file = data / "article_categories.yml"
    article = ROOT / "docs" / "articles" / f"{args.topic}.md"
    publications = load_yaml(publication_file)
    catalog = load_yaml(catalog_file)
    notice = publications.get(args.topic, {})
    if notice.get("status") == "withdrawn":
        raise ValueError("A withdrawn topic needs an editorial decision before a release.")
    items = notice.get("editions", [{"version": "P1"}] if article.exists() else [])
    version = f"P{len(items) + 1}"
    updates = {}
    if article.exists():
        if not args.correction:
            raise ValueError("Give the public correction summary with --correction.")
        previous = items[-1]["version"]
        snapshot = data / "editions" / args.topic / f"{previous.lower()}.md"
        updates[snapshot] = article.read_bytes()
        errata_file = data / "errata.yml"
        errata = load_yaml(errata_file)
        errata.setdefault(args.topic, []).append({
            "date": date.today().isoformat(), "version": previous, "status": f"更正於 {version}", "summary": args.correction,
        })
        updates[errata_file] = yaml_bytes(errata)
    else:
        category = catalog.get(args.category)
        if category is None:
            raise ValueError("Select a category from data/article_categories.yml.")
        if args.subcategory:
            if args.subcategory not in category.get("subcategories", {}):
                raise ValueError("Select a subcategory from data/article_categories.yml.")
            category["subcategories"][args.subcategory].append(args.topic)
        else:
            category.setdefault("articles", []).append(args.topic)
        updates[catalog_file] = yaml_bytes(catalog)

    images = attachments(db, args.case, args.version)
    if images and not args.rights_note:
        raise ValueError("Record the public credit and license for the attached figures.")
    title, _ = parse_manuscript(case["source"], images)
    for name, content in images.items():
        updates[ROOT / "docs/media" / args.topic / version.lower() / name] = content
    fields, body = manuscript_parts(case["source"])
    source = FIGURE.sub(lambda match: match[1] + f"../media/{args.topic}/{version.lower()}/{match[2]}",
                        body.lstrip("\n"))
    meta = {"title": title}
    for key, supplied in (("prerequisites", args.requires), ("optional_prerequisites", args.optional)):
        if key in fields and supplied and supplied != fields[key]:
            raise ValueError(f"{key} differs from the confirmed manuscript.")
        meta[key] = fields.get(key, supplied)
    updates[article] = b"---\n" + yaml_bytes(meta) + b"---\n\n" + source.encode()
    submitted_on = datetime.fromisoformat(case["first_received"]).astimezone(PUBLICATION_TIMEZONE).date()
    entry = {"version": version, "authors": args.credit or [case["author"]], "submitted_on": submitted_on.isoformat(),
             "date": date.today().isoformat(),
             "reviewed_on": review["recorded"][:10], "license": "CC BY 4.0"}
    if args.rights_note:
        entry["rights_note"] = args.rights_note
    publications[args.topic] = {"editions": [*items, entry]}
    updates[publication_file] = yaml_bytes(publications)
    validate_updates(updates)
    site = load_config(config_file=str(ROOT / "mkdocs.yml"))["site_url"].rstrip("/")
    url = f"{site}/articles/{args.topic}--{version.lower()}/"
    db.execute("INSERT INTO releases VALUES (?, ?, ?, ?, ?, ?)",
               (args.case, args.version, args.topic, version, url, now()))
    db.execute("UPDATE cases SET state='released' WHERE id=?", (args.case,))
    install(updates)
    print(f"{args.topic} {version} · {args.case} v{args.version}")


def public_notice(db, args):
    file = ROOT / "data" / ("errata.yml" if args.action == "erratum" else "publications.yml")
    if not TOPIC.fullmatch(args.topic) or not (ROOT / "docs/articles" / f"{args.topic}.md").is_file():
        raise ValueError("Choose a published topic.")
    records = load_yaml(file)
    if args.action == "erratum":
        record = {"date": date.today().isoformat(), "version": args.edition,
                  "status": args.status, "summary": args.summary}
        if args.issue:
            record["url"] = args.issue
        records.setdefault(args.topic, []).append(record)
    else:
        records.setdefault(args.topic, {}).update(status="withdrawn", notice=args.summary)
    updates = {file: yaml_bytes(records)}
    validate_updates(updates)
    install(updates)


def status(db, args):
    case = current(db, args.case, editable=False)
    print(f"{args.case} · {case['state']}")
    for row in db.execute("""
        SELECT v.number, v.digest, r.decision, p.digest AS preview_digest,
        c.preview_digest AS confirmation_digest, s.topic, s.edition, s.url, a.due
        FROM versions v
        LEFT JOIN reviews r USING(case_id, number)
        LEFT JOIN assignments a USING(case_id, number)
        LEFT JOIN previews p USING(case_id, number)
        LEFT JOIN confirmations c USING(case_id, number)
        LEFT JOIN releases s USING(case_id, number)
        WHERE v.case_id=? ORDER BY v.number
    """, (args.case,)):
        print(f"v{row['number']} · {row['digest']} · {row['decision'] or 'review pending'}")
        for field in ("due", "preview_digest", "confirmation_digest", "topic", "edition", "url"):
            if row[field]:
                print(f"  {field}: {row[field]}")
    for row in db.execute("SELECT task, SUM(minutes) AS total FROM work_log WHERE case_id=? GROUP BY task", (args.case,)):
        print(f"{row['task']}: {row['total']} min")


def export_preview(db, args):
    if args.output.resolve().is_relative_to(ROOT):
        raise ValueError("Save private previews outside the publication workspace.")
    table = "pdf_previews" if args.format == "pdf" else "previews"
    row = db.execute(f"SELECT content FROM {table} WHERE case_id=? AND number=?",
                     (args.case, args.version)).fetchone()
    if not row:
        raise ValueError("No preview has been recorded for this version.")
    with args.output.open("xb") as stream:
        stream.write(row["content"])


def log_time(db, args):
    current(db, args.case, editable=False)
    if args.minutes < 1:
        raise ValueError("Elapsed minutes must be positive.")
    db.execute("INSERT INTO work_log VALUES (?, ?, ?, ?)", (args.case, args.task, args.minutes, now()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, required=True)
    commands = parser.add_subparsers(dest="action", required=True)

    def command(name, handler, *, version=False, topic=False):
        cmd = commands.add_parser(name)
        cmd.add_argument("topic" if topic else "case")
        if version:
            cmd.add_argument("--version", type=int, required=True)
        cmd.set_defaults(handler=handler)
        return cmd

    for action in ("receive", "revise"):
        cmd = command(action, receive)
        cmd.add_argument("source", type=Path)
        cmd.add_argument("--figure", type=Path, action="append", default=[])
        if action == "receive":
            cmd.add_argument("--author", required=True)
            cmd.add_argument("--contact", help="Private email/contact reference")
    cmd = command("assign", assign, version=True)
    cmd.add_argument("--reviewer", required=True)
    cmd.add_argument("--due", required=True)
    command("review-packet", review_packet, version=True).add_argument("--output", type=Path, required=True)
    command("record-pdf", record_pdf, version=True).add_argument("file", type=Path)
    cmd = command("review", record_review, version=True)
    cmd.add_argument("--reviewer", required=True)
    cmd.add_argument("--decision", choices=("approve", "revise", "decline"), required=True)
    cmd.add_argument("--notes", type=Path, required=True)
    command("preview", preview, version=True).add_argument("--output", type=Path, required=True)
    cmd = command("export-preview", export_preview, version=True)
    cmd.add_argument("--output", type=Path, required=True)
    cmd.add_argument("--format", choices=("pdf", "html"), default="html")
    cmd = command("confirm", confirmation, version=True)
    cmd.add_argument("--format", choices=("pdf", "html"), default="html")
    for option in ("reply", "rights"):
        cmd.add_argument("--" + option, type=Path, required=True)
    cmd = command("publish", publish, version=True)
    cmd.add_argument("topic")
    for option in ("category", "subcategory", "correction", "rights-note"):
        cmd.add_argument("--" + option)
    for option in ("requires", "optional", "credit"):
        cmd.add_argument("--" + option, action="append", default=[])
    cmd = command("erratum", public_notice, topic=True)
    cmd.add_argument("--edition", required=True)
    cmd.add_argument("--issue")
    cmd.add_argument("--status", required=True)
    cmd.add_argument("--summary", required=True)
    command("retract", public_notice, topic=True).add_argument("--summary", required=True)
    for action in ("pause", "resume", "withdraw"):
        command(action, change_case_status)
    command("status", status)
    cmd = command("time", log_time)
    cmd.add_argument("task")
    cmd.add_argument("minutes", type=int)

    args = parser.parse_args()
    if hasattr(args, "case") and not CASE.fullmatch(args.case):
        parser.error("Use a private case identifier such as ED-01.")
    previous_umask = os.umask(0o077)
    try:
        with closing(sqlite3.connect(init_archive(args.archive))) as db:
            db.row_factory = sqlite3.Row
            db.execute("PRAGMA foreign_keys = ON")
            db.executescript(SCHEMA)
            with db:
                db.execute("BEGIN IMMEDIATE")
                args.handler(db, args)
    except (ValueError, OSError, sqlite3.Error, yaml.YAMLError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")
    finally:
        os.umask(previous_umask)


if __name__ == "__main__":
    main()
