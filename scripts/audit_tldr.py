#!/usr/bin/env python3
"""Audit TL;DR and anti-AI-slop invariants across all blog posts."""

import re
import sys
import yaml
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DOCS_DIR = BASE_DIR / "docs"

FORBIDDEN_OPENERS_RE = re.compile(
    r"^(?:veja como|neste artigo|descubra por que|descubra como|saiba como|entenda como|"
    r"em um mundo onde|cada vez mais|in this article|discover how|discover why|learn how|"
    r"explore how|this post explores|a deep dive into)\b",
    re.IGNORECASE,
)

FORBIDDEN_SLOP_RE = re.compile(
    r"\b(?:crucial|transformador|transformadora|revolucion[aá]rio|revolucion[aá]ria|"
    r"robusto|robusta|hol[ií]stico|hol[ií]stica|paradigma|jornada|alavancar|potencializar|"
    r"destravar valor|ecossistema vibrante|game-changer|seamless|delve|tapestry|testament|"
    r"groundbreaking|cutting-edge|unlocking|fostering|underscoring|highlighting)\b",
    re.IGNORECASE,
)

NEGATIVE_PARALLELISM_RE = re.compile(
    r"\b(?:n[aã]o [eé] (?:apenas|s[oó]|sobre)\b.*?\b[eé] (?:sobre)?|it['’]?s not just\b.*?\bit['’]?s|"
    r"it is not just\b.*?\bit is|not only\b.*?\bbut also)\b",
    re.IGNORECASE,
)


def audit_post(path: Path, is_pt: bool) -> list[str]:
    errors = []
    raw = path.read_text(encoding="utf-8")
    parts = raw.split("---")
    if len(parts) < 3:
        return [f"{path.name}: missing YAML frontmatter"]
    meta = yaml.safe_load(parts[1]) or {}

    tldr = meta.get("tldr")
    if not tldr or not isinstance(tldr, str):
        errors.append(f"{path.name}: missing 'tldr'")
        return errors

    tldr_clean = tldr.strip()
    if len(tldr_clean) < 75 or len(tldr_clean) > 140:
        errors.append(f"{path.name}: tldr length {len(tldr_clean)} outside 75..140 -> {tldr_clean!r}")

    if tldr_clean.lower().startswith("tl;dr"):
        errors.append(f"{path.name}: tldr must not repeat 'TL;DR' prefix (added by template)")

    if is_pt and ("(" in tldr_clean or ")" in tldr_clean):
        errors.append(f"{path.name}: parentheses found in PT tldr")
    if "—" in tldr_clean or "–" in tldr_clean:
        errors.append(f"{path.name}: em/en-dash found in tldr")

    if FORBIDDEN_OPENERS_RE.search(tldr_clean):
        errors.append(f"{path.name}: AI-slop opener in tldr -> {tldr_clean!r}")
    if FORBIDDEN_SLOP_RE.search(tldr_clean):
        errors.append(f"{path.name}: banned AI-slop vocabulary in tldr -> {tldr_clean!r}")
    if NEGATIVE_PARALLELISM_RE.search(tldr_clean):
        errors.append(f"{path.name}: negative parallelism in tldr -> {tldr_clean!r}")

    pts = meta.get("tldr_points")
    if pts is not None:
        if not isinstance(pts, list) or len(pts) > 2 or len(pts) == 0:
            errors.append(f"{path.name}: tldr_points must have 1 to 2 items")
        else:
            for idx, item in enumerate(pts, 1):
                s = str(item).strip()
                if len(s) < 25 or len(s) > 130:
                    errors.append(f"{path.name}: tldr_points[{idx}] length {len(s)} outside 25..130")
                if is_pt and ("(" in s or ")" in s):
                    errors.append(f"{path.name}: parentheses in tldr_points[{idx}]")
                if "—" in s or "–" in s:
                    errors.append(f"{path.name}: dash in tldr_points[{idx}]")
                if FORBIDDEN_SLOP_RE.search(s) or NEGATIVE_PARALLELISM_RE.search(s):
                    errors.append(f"{path.name}: slop in tldr_points[{idx}] -> {s!r}")

    return errors


def main() -> int:
    all_errors = []
    en_posts = sorted((DOCS_DIR / "post").glob("*.md"))
    pt_posts = sorted((DOCS_DIR / "pt" / "post").glob("*.md"))
    for p in en_posts:
        all_errors.extend(audit_post(p, is_pt=False))
    for p in pt_posts:
        all_errors.extend(audit_post(p, is_pt=True))

    if all_errors:
        print(f"AUDIT FAILED ({len(all_errors)} issues across {len(en_posts) + len(pt_posts)} posts):")
        for e in all_errors[:40]:
            print(" -", e)
        if len(all_errors) > 40:
            print(f" ... and {len(all_errors) - 40} more")
        return 1

    print(f"PASS: TL;DR & Anti-AI-Slop audit passed on all {len(en_posts)} EN + {len(pt_posts)} PT posts.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
