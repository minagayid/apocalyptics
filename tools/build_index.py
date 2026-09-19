#!/usr/bin/env python3
"""
build_index.py — turn the Apocalyptics library into a static, offline website.

Reads every Markdown file under library/ (and the top-level docs/ and
checklists/) and generates a self-contained set of HTML pages in ./site/ that
open in any browser with NO internet, NO server, and NO dependencies beyond the
Python standard library. This is the "works on a salvaged laptop" reading path.

Usage:
    python3 tools/build_index.py                 # build into ./site
    python3 tools/build_index.py --incremental   # reuse unchanged pages
    python3 tools/build_index.py --check         # validate links only
    python3 tools/build_index.py --out /mnt/x    # build into a chosen dir

Design goals: dependency-free, deterministic, and robust to missing tools —
because it has to run on whatever survives.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
# Directories of Markdown to include, in reading order.
CONTENT_DIRS = ["library", "docs", "checklists"]
EXTRA_FILES = ["README.md", "acquire/manifest.md"]
BUILDER_VERSION = "2"
CACHE_FILENAME = ".build-index-cache.json"


# --------------------------------------------------------------------------
# A deliberately small, dependency-free Markdown -> HTML converter.
# It handles the subset this library uses: headings, lists, tables, code
# fences, blockquotes, inline code/bold/italic, and links. Not CommonMark;
# just enough to render our own content faithfully and safely (escaped).
# --------------------------------------------------------------------------
def _inline(text: str) -> str:
    """Convert inline markdown on already-escaped text."""
    # links: [label](target)  -> rewrite .md targets to .html
    def link_sub(m: re.Match) -> str:
        label, target = m.group(1), m.group(2)
        if not re.match(r"^[a-z]+://", target) and target.endswith(".md"):
            target = target[:-3] + ".html"
        elif "/" in target and target.endswith(".md"):
            target = target[:-3] + ".html"
        return f'<a href="{target}">{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link_sub, text)
    # inline code
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    # bold then italic
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    return text


def _table(rows: list[str]) -> str:
    """Render a GitHub-style pipe table from its raw lines."""
    def cells(line: str) -> list[str]:
        line = line.strip().strip("|")
        return [c.strip() for c in line.split("|")]

    header = cells(rows[0])
    body = rows[2:]  # rows[1] is the --- separator
    out = ["<table>", "<thead><tr>"]
    out += [f"<th>{_inline(html.escape(c))}</th>" for c in header]
    out.append("</tr></thead><tbody>")
    for r in body:
        if not r.strip():
            continue
        out.append("<tr>" + "".join(
            f"<td>{_inline(html.escape(c))}</td>" for c in cells(r)
        ) + "</tr>")
    out.append("</tbody></table>")
    return "\n".join(out)


def md_to_html(md: str) -> str:
    lines = md.splitlines()
    out: list[str] = []
    i = 0
    list_stack: list[str] = []  # 'ul' or 'ol'

    def close_lists():
        while list_stack:
            out.append(f"</{list_stack.pop()}>")

    while i < len(lines):
        line = lines[i]

        # fenced code block
        if line.startswith("```"):
            close_lists()
            i += 1
            code: list[str] = []
            while i < len(lines) and not lines[i].startswith("```"):
                code.append(html.escape(lines[i]))
                i += 1
            i += 1  # skip closing fence
            out.append("<pre><code>" + "\n".join(code) + "</code></pre>")
            continue

        # table: a header line followed by a |---| separator
        if "|" in line and i + 1 < len(lines) and re.match(
            r"^\s*\|?[\s:\-|]+\|?\s*$", lines[i + 1]
        ) and "-" in lines[i + 1]:
            close_lists()
            tbl = [line, lines[i + 1]]
            i += 2
            while i < len(lines) and "|" in lines[i] and lines[i].strip():
                tbl.append(lines[i])
                i += 1
            out.append(_table(tbl))
            continue

        # blockquote
        if line.startswith(">"):
            close_lists()
            quote: list[str] = []
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(_inline(html.escape(lines[i].lstrip(">").strip())))
                i += 1
            out.append("<blockquote>" + "<br>".join(quote) + "</blockquote>")
            continue

        # headings
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            close_lists()
            level = len(m.group(1))
            out.append(f"<h{level}>{_inline(html.escape(m.group(2)))}</h{level}>")
            i += 1
            continue

        # ordered list
        m = re.match(r"^\s*\d+\.\s+(.*)$", line)
        if m:
            if not list_stack or list_stack[-1] != "ol":
                close_lists()
                list_stack.append("ol")
                out.append("<ol>")
            out.append(f"<li>{_inline(html.escape(m.group(1)))}</li>")
            i += 1
            continue

        # unordered list (supports checkboxes)
        m = re.match(r"^\s*[-*]\s+(.*)$", line)
        if m:
            if not list_stack or list_stack[-1] != "ul":
                close_lists()
                list_stack.append("ul")
                out.append("<ul>")
            item = m.group(1)
            item = re.sub(r"^\[ \]\s*", "☐ ", item)  # empty checkbox
            item = re.sub(r"^\[[xX]\]\s*", "☑ ", item)  # checked
            out.append(f"<li>{_inline(html.escape(item))}</li>")
            i += 1
            continue

        # blank line
        if not line.strip():
            close_lists()
            i += 1
            continue

        # horizontal rule
        if re.match(r"^\s*---+\s*$", line):
            close_lists()
            out.append("<hr>")
            i += 1
            continue

        # paragraph
        close_lists()
        out.append(f"<p>{_inline(html.escape(line.strip()))}</p>")
        i += 1

    close_lists()
    return "\n".join(out)


PAGE = """<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Apocalyptics</title>
<style>
  :root {{ color-scheme: light dark; }}
  * {{ box-sizing: border-box; }}
  body {{ font-family: Georgia, 'Times New Roman', serif; line-height: 1.6;
    max-width: 820px; margin: 0 auto; padding: 1.5rem; color: #1a1a1a;
    background: #fbfaf7; }}
  @media (prefers-color-scheme: dark) {{
    body {{ color: #e6e6e6; background: #16171a; }}
    a {{ color: #7db4ff; }}
    code, pre {{ background: #26282c; }}
    blockquote {{ background: #202226; border-color: #555; }}
    th {{ background: #26282c; }}
    tr:nth-child(even) td {{ background: #1c1e22; }}
  }}
  header nav {{ font-family: system-ui, sans-serif; font-size: .85rem;
    margin-bottom: 1.5rem; padding-bottom: .75rem; border-bottom: 1px solid #ccc; }}
  h1, h2, h3, h4 {{ font-family: system-ui, sans-serif; line-height: 1.25; }}
  h1 {{ font-size: 1.8rem; }} h2 {{ margin-top: 2rem; }}
  a {{ color: #0b5cad; }}
  code {{ background: #eee; padding: .1em .35em; border-radius: 3px;
    font-family: ui-monospace, Menlo, Consolas, monospace; font-size: .9em; }}
  pre {{ background: #eee; padding: 1rem; overflow-x: auto; border-radius: 6px; }}
  pre code {{ background: none; padding: 0; }}
  blockquote {{ background: #f0eee8; border-left: 4px solid #b8a; margin: 1rem 0;
    padding: .5rem 1rem; }}
  table {{ border-collapse: collapse; width: 100%; margin: 1rem 0;
    font-family: system-ui, sans-serif; font-size: .9rem; display: block;
    overflow-x: auto; }}
  th, td {{ border: 1px solid #bbb; padding: .4rem .6rem; text-align: left;
    vertical-align: top; }}
  th {{ background: #efece6; }}
  footer {{ margin-top: 3rem; padding-top: 1rem; border-top: 1px solid #ccc;
    font-family: system-ui, sans-serif; font-size: .8rem; opacity: .7; }}
</style>
</head><body>
<header><nav><a href="{root}index.html">&#127968; Library home</a>{crumb}</nav></header>
<main>
{body}
</main>
<footer>Apocalyptics &mdash; offline knowledge library. Generated by
tools/build_index.py. This page needs no internet or server.</footer>
</body></html>
"""


def rel_root(depth: int) -> str:
    return "../" * depth if depth else ""


def _gather_markdown(root: Path = REPO_ROOT) -> list[Path]:
    """Return source pages in deterministic order, without duplicate paths."""
    md_files: list[Path] = []
    seen: set[Path] = set()
    for d in CONTENT_DIRS:
        base = root / d
        if base.is_dir():
            for path in sorted(base.rglob("*.md")):
                if path not in seen:
                    md_files.append(path)
                    seen.add(path)
    for f in EXTRA_FILES:
        path = root / f
        if path.is_file() and path not in seen:
            md_files.append(path)
            seen.add(path)
    return md_files


def validate_sources(md_files: list[Path] | None = None, *, root: Path = REPO_ROOT) -> list[str]:
    """Validate source-page uniqueness and local Markdown links."""
    md_files = md_files or _gather_markdown(root)
    known = {path.resolve() for path in md_files}
    errors: list[str] = []
    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for source in md_files:
        text = source.read_text(encoding="utf-8")
        for target in link_re.findall(text):
            target = target.strip().split("#", 1)[0].split("?", 1)[0]
            if not target or re.match(r"^[a-z]+://", target) or target.startswith("mailto:"):
                continue
            if not target.endswith(".md"):
                continue
            candidate = (source.parent / target).resolve()
            if candidate not in known:
                errors.append(f"{source.relative_to(root)}: missing Markdown link target {target}")
    return errors


def _digest(text: str) -> str:
    payload = f"{BUILDER_VERSION}\n{PAGE}\n{text}".encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _write_text(path: Path, text: str) -> bool:
    """Write atomically only when content changes; return whether it changed."""
    if path.is_file():
        try:
            if path.read_text(encoding="utf-8") == text:
                return False
        except OSError:
            pass
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as handle:
        handle.write(text)
        temporary = Path(handle.name)
    os.replace(temporary, path)
    return True


def build(out_dir: Path, *, incremental: bool = False) -> int:
    out_dir.mkdir(parents=True, exist_ok=True)
    pages: list[tuple[str, Path]] = []  # (title, relative html path)

    md_files = _gather_markdown()
    errors = validate_sources(md_files)
    if errors:
        raise ValueError("source validation failed:\n" + "\n".join(errors))

    cache_path = out_dir / CACHE_FILENAME
    old_cache: dict[str, object] = {}
    if incremental and cache_path.is_file():
        try:
            loaded = json.loads(cache_path.read_text(encoding="utf-8"))
            if loaded.get("builder_version") == BUILDER_VERSION:
                old_cache = loaded
        except (OSError, json.JSONDecodeError, AttributeError):
            old_cache = {}
    old_pages = old_cache.get("pages", {}) if isinstance(old_cache.get("pages", {}), dict) else {}
    new_pages: dict[str, str] = {}
    changed = 0

    count = 0
    for src in md_files:
        rel = src.relative_to(REPO_ROOT)
        rel_html = rel.with_suffix(".html")
        depth = len(rel_html.parts) - 1
        text = src.read_text(encoding="utf-8")

        # title = first heading, else filename
        m = re.search(r"^#\s+(.*)$", text, re.MULTILINE)
        title = m.group(1).strip() if m else src.stem

        body = md_to_html(text)
        crumb = f" &nbsp;/&nbsp; {html.escape(str(rel))}"
        page = PAGE.format(
            title=html.escape(title),
            root=rel_root(depth),
            crumb=crumb,
            body=body,
        )
        dest = out_dir / rel_html
        digest = _digest(text)
        new_pages[rel_html.as_posix()] = digest
        if not incremental or old_pages.get(rel_html.as_posix()) != digest or not dest.is_file():
            changed += int(_write_text(dest, page))
        pages.append((title, rel_html))
        count += 1

    _write_home(out_dir, pages)
    if incremental:
        _write_text(cache_path, json.dumps({"builder_version": BUILDER_VERSION, "pages": new_pages}, indent=2) + "\n")
    if incremental:
        print(f"Changed {changed} page(s); reused {count - changed} unchanged page(s).")
    return count


def _write_home(out_dir: Path, pages: list[tuple[str, Path]]) -> None:
    # Group pages by top-level directory for a tidy home index.
    groups: dict[str, list[tuple[str, Path]]] = {}
    for title, path in pages:
        top = path.parts[0] if len(path.parts) > 1 else "."
        groups.setdefault(top, []).append((title, path))

    order = ["library", "docs", "checklists", "acquire", "."]
    body = ["# Apocalyptics — offline knowledge library",
            "",
            "A self-contained library for preserving human knowledge and "
            "rebuilding capability after a large-scale disruption. "
            "Everything here works offline.",
            ""]
    heading = {
        "library": "The Library (read in order)",
        "docs": "How the system works",
        "checklists": "Physical preparation checklists",
        "acquire": "Getting the large external archives",
        ".": "Overview",
    }
    for key in order + [k for k in groups if k not in order]:
        if key not in groups:
            continue
        body.append(f"## {heading.get(key, key)}")
        for title, path in sorted(groups[key], key=lambda t: str(t[1])):
            body.append(f"- [{title}]({path.as_posix()})")
        body.append("")

    home_html = PAGE.format(
        title="Home",
        root="",
        crumb="",
        body=md_to_html("\n".join(body)),
    )
    _write_text(out_dir / "index.html", home_html)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Build the offline HTML library.")
    ap.add_argument("--out", default=str(REPO_ROOT / "site"),
                    help="output directory (default: ./site)")
    ap.add_argument("--incremental", action="store_true",
                    help="reuse unchanged generated pages using a local content cache")
    ap.add_argument("--check", action="store_true",
                    help="validate source links without generating pages")
    args = ap.parse_args(argv)
    out_dir = Path(args.out).resolve()
    if args.check:
        md_files = _gather_markdown()
        errors = validate_sources(md_files)
        if errors:
            for error in errors:
                print(f"ERROR: {error}", file=sys.stderr)
            return 1
        print(f"Validated {len(md_files)} Markdown source page(s) and local links.")
        return 0
    n = build(out_dir, incremental=args.incremental)
    index = out_dir / "index.html"
    print(f"Built {n} pages into {out_dir}")
    print(f"Open: {index}")
    print("No server needed — open index.html in any browser.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
