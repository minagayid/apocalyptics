#!/usr/bin/env python3
"""Build a readable PDF from the Apocalyptics research paper Markdown."""

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
)


LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def inline_markup(value: str) -> str:
    escaped = html.escape(value, quote=False)

    def link(match: re.Match[str]) -> str:
        label = html.escape(match.group(1), quote=False)
        url = html.escape(match.group(2), quote=True)
        return f'<a href="{url}" color="#145a8d">{label}</a>'

    escaped = LINK_RE.sub(link, escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", escaped)
    escaped = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", escaped)
    escaped = re.sub(r"`([^`]+)`", r"<font name='Courier'>\1</font>", escaped)
    return escaped


def parse_markdown(path: Path, styles):
    lines = path.read_text(encoding="utf-8").splitlines()
    story = []
    paragraph_lines: list[str] = []
    bullets: list[str] = []
    code_lines: list[str] = []
    in_code = False
    in_references = False

    def flush_paragraph():
        nonlocal paragraph_lines
        if paragraph_lines:
            text = " ".join(part.strip() for part in paragraph_lines).strip()
            if text:
                style_name = "ReferenceCustom" if in_references else "BodyTextCustom"
                story.append(Paragraph(inline_markup(text), styles[style_name]))
                story.append(Spacer(1, 1.2 * mm if in_references else 3 * mm))
            paragraph_lines = []

    def flush_bullets():
        nonlocal bullets
        if bullets:
            items = [ListItem(Paragraph(inline_markup(item), styles["BodyTextCustom"]), leftIndent=4 * mm) for item in bullets]
            story.append(ListFlowable(items, bulletType="bullet", leftIndent=7 * mm, bulletFontName="Helvetica", bulletFontSize=7))
            story.append(Spacer(1, 2 * mm))
            bullets = []

    def flush_code():
        nonlocal code_lines
        if code_lines:
            story.append(Preformatted("\n".join(code_lines), styles["CodeCustom"]))
            story.append(Spacer(1, 3 * mm))
            code_lines = []

    for raw in lines:
        line = raw.rstrip()
        if line.strip() == "```":
            if in_code:
                flush_code()
                in_code = False
            else:
                flush_paragraph()
                flush_bullets()
                in_code = True
            continue
        if in_code:
            code_lines.append(line)
            continue
        if not line.strip():
            flush_paragraph()
            flush_bullets()
            continue
        if line.startswith("# "):
            flush_paragraph(); flush_bullets()
            story.append(Paragraph(inline_markup(line[2:]), styles["TitleCustom"]))
            story.append(Spacer(1, 5 * mm))
            continue
        if line.startswith("## "):
            flush_paragraph(); flush_bullets()
            in_references = line[3:].strip().lower() == "references"
            story.append(Paragraph(inline_markup(line[3:]), styles["Heading1Custom"]))
            story.append(Spacer(1, 2 * mm))
            continue
        if line.startswith("### "):
            flush_paragraph(); flush_bullets()
            story.append(Paragraph(inline_markup(line[4:]), styles["Heading2Custom"]))
            story.append(Spacer(1, 1 * mm))
            continue
        if line.startswith("> "):
            flush_paragraph(); flush_bullets()
            story.append(Paragraph(inline_markup(line[2:]), styles["QuoteCustom"]))
            story.append(Spacer(1, 2 * mm))
            continue
        if re.match(r"^[-*] ", line):
            flush_paragraph()
            bullets.append(re.sub(r"^[-*] ", "", line))
            continue
        if re.match(r"^\d+\. ", line):
            flush_paragraph()
            bullets.append(re.sub(r"^\d+\. ", "", line))
            continue
        if line == "---":
            flush_paragraph(); flush_bullets()
            story.append(Spacer(1, 2 * mm))
            continue
        paragraph_lines.append(line)

    if in_code:
        flush_code()
    flush_paragraph()
    flush_bullets()
    return story


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#c7d2d9"))
    canvas.line(18 * mm, 14 * mm, 192 * mm, 14 * mm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#52616b"))
    canvas.drawString(18 * mm, 9 * mm, "Apocalyptics research release 1.0.0")
    canvas.drawRightString(192 * mm, 9 * mm, f"Page {doc.page}")
    canvas.restoreState()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="TitleCustom", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=20, leading=25, alignment=TA_CENTER, textColor=colors.HexColor("#173f5f"), spaceAfter=8 * mm))
    styles.add(ParagraphStyle(name="Heading1Custom", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=colors.HexColor("#173f5f"), spaceBefore=5 * mm, keepWithNext=True))
    styles.add(ParagraphStyle(name="Heading2Custom", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=colors.HexColor("#235b78"), spaceBefore=3 * mm, keepWithNext=True))
    styles.add(ParagraphStyle(name="BodyTextCustom", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.4, leading=13, alignment=TA_LEFT, textColor=colors.HexColor("#1e2529")))
    styles.add(ParagraphStyle(name="ReferenceCustom", parent=styles["BodyTextCustom"], fontSize=8.5, leading=10.2, spaceAfter=0))
    styles.add(ParagraphStyle(name="QuoteCustom", parent=styles["BodyTextCustom"], leftIndent=8 * mm, rightIndent=5 * mm, borderColor=colors.HexColor("#b5c9d4"), borderWidth=0.6, borderPadding=3 * mm, textColor=colors.HexColor("#3d5665")))
    styles.add(ParagraphStyle(name="CodeCustom", parent=styles["Code"], fontName="Courier", fontSize=7.5, leading=10, backColor=colors.HexColor("#f1f5f7"), borderColor=colors.HexColor("#d6e0e5"), borderWidth=0.5, borderPadding=3 * mm))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(args.output), pagesize=A4, rightMargin=18 * mm, leftMargin=18 * mm, topMargin=17 * mm, bottomMargin=19 * mm, title="Apocalyptics: A Layered, Offline-First Archive", author="minagayid / Apocalyptics project")
    doc.build(parse_markdown(args.input, styles), onFirstPage=add_page_number, onLaterPages=add_page_number)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
