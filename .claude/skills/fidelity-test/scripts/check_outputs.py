#!/usr/bin/env python3
"""Check that a fidelity review follows the output formats and matches its deck.

Usage: check_outputs.py review.md titles.txt [--values 3]

titles.txt holds the finished deck's slides, one per line, in order, as
"Title | Description" with the exact words on the slide.
Exits 0 if everything passes and 1 if anything needs fixing.
"""
import argparse
import html
import re
import sys

MAX_TITLE_WORDS = 6
SECTIONS = ("Simple diagram and written brief", "Tribal affiliation summary")
WARN = "\u26a0"

NODE = re.compile(r'\b(S\d+)\s*\[\s*"(.*?)"\s*\]')
SUMMARY = re.compile(r'\b(N\d+)\s*\[\s*"(.*?)"\s*\]')
SUBGRAPH = re.compile(r'^\s*subgraph\s+\w+\s*\[\s*"(.*?)"\s*\]\s*$(.*?)^\s*end\s*$', re.M | re.S)
LABEL = re.compile(r"^<b>(.*?)</b>\s*<br\s*/?>\s*(.*)$", re.S)
# A sentence end followed by the start of another, ignoring common abbreviations.
ABBREVIATION = re.compile(r"\b(?:vs|e\.g|i\.e|etc|approx|Inc|Dr|Mr|Ms|No|St|U\.S)\.", re.I)
SENTENCE_BREAK = re.compile(r"[.!?][\"')\u201d*]*\s+[\"'(\u201c*]*[A-Z0-9]")


def clean(text):
    text = text.replace("#quot;", '"').replace("#amp;", "&")
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    text = text.replace(WARN, "").replace("\ufe0f", "")
    text = text.translate(str.maketrans("\u2018\u2019\u201c\u201d", "''\"\""))
    return re.sub(r"\s+", " ", text).strip()


def words(text):
    return [w for w in clean(text).split() if re.search(r"\w", w)]


def same_text(a, b):
    return clean(a).lower() == clean(b).lower()


def split_sections(text):
    parts = re.split(r"^## +(.+?)\s*$", text, flags=re.M)
    return dict(zip(parts[1::2], parts[2::2]))


def check_diagram(body, titles, descriptions, errors):
    """Return the set of slide numbers marked as gaps."""
    block = re.search(r"```mermaid\s*\n(.*?)```", body, re.S)
    if not block:
        errors.append("Diagram: no ```mermaid block found")
        return set()
    code = block.group(1)
    nodes = NODE.findall(code)
    ids = [node_id for node_id, _ in nodes]
    expected = [f"S{i}" for i in range(1, len(titles) + 1)]
    if ids != expected:
        errors.append(
            f"Diagram: expected nodes S1 to S{len(titles)} once each, in order; found {', '.join(ids) or 'none'}"
        )

    marked = set()
    for node_id, label in nodes:
        number = int(node_id[1:])
        if WARN in label:
            marked.add(number)
        parts = LABEL.match(label.strip())
        if not parts:
            errors.append(f"Diagram {node_id}: label should be <b>Title</b><br/>description")
            continue
        title, description = parts.groups()
        if not 1 <= number <= len(titles):
            continue
        for name, found, wanted in (
            ("title", title, titles[number - 1]),
            ("description", description, descriptions[number - 1]),
        ):
            if not same_text(found, wanted):
                errors.append(f'Diagram {node_id}: {name} "{clean(found)}" does not match the slide: "{clean(wanted)}"')

    for index, (name, group) in enumerate(SUBGRAPH.findall(code)):
        group_titles = [LABEL.match(label.strip()) for _, label in NODE.findall(group)]
        group_titles = [parts.group(1) if parts else "" for parts in group_titles]
        position = 1 if index == 0 else 0  # the cover comes before the first intro slide
        if len(group_titles) <= position or not same_text(group_titles[position], name):
            where = "right after the cover" if index == 0 else "first in the section"
            errors.append(f'Diagram section "{clean(name)}": needs an intro slide with that title, {where}')

    depth = 0
    for line in code.splitlines():
        stripped = line.strip()
        if stripped.startswith("subgraph"):
            depth += 1
        elif stripped == "end":
            depth -= 1
        elif depth == 0:
            for node_id, _ in NODE.findall(line) + SUMMARY.findall(line):
                errors.append(f"Diagram {node_id}: not inside a subgraph")
    if depth != 0:
        errors.append("Diagram: subgraph and end lines do not balance")

    classed = set()
    for group in re.findall(r"^\s*class\s+([S\d,\s]+?)\s+gap\b", code, re.M):
        classed.update(int(n) for n in re.findall(r"S(\d+)", group))
    if classed != marked:
        errors.append(
            f"Diagram: slides marked {WARN} {sorted(marked)} differ from the gap class {sorted(classed)}"
        )
    return marked


def check_brief(body, slide_count, errors):
    """Check the summaries beside the slides and the gap list; return the slides with a gap."""
    block = re.search(r"```mermaid\s*\n(.*?)```", body, re.S)
    code = block.group(1) if block else ""
    summaries = SUMMARY.findall(code)
    expected = [f"N{i}" for i in range(1, slide_count + 1)]
    ids = [node_id for node_id, _ in summaries]
    if ids != expected:
        errors.append(
            f"Brief: expected summaries N1 to N{slide_count} once each, in order; found {', '.join(ids) or 'none'}"
        )
    for node_id, text in summaries:
        plain = ABBREVIATION.sub(lambda m: m.group(0).replace(".", ""), clean(text))
        if not plain:
            errors.append(f"Brief {node_id}: summary is empty")
        elif SENTENCE_BREAK.search(plain):
            errors.append(f"Brief {node_id}: more than one sentence")
    if slide_count > 1 and " ~~~ ".join(expected) not in re.sub(r"\s*~~~\s*", " ~~~ ", code):
        errors.append("Brief: join the summaries in order with ~~~ so each lines up beside its slide")

    flagged = set()
    parts = re.split(r"^### +Gaps to fill\s*$", body, flags=re.M)
    if len(parts) != 2:
        errors.append('Brief: expected one "### Gaps to fill" list')
        return flagged
    for line in parts[1].splitlines():
        if not re.match(r"^[-*]\s", line):
            continue
        text = line.replace("\ufe0f", "").replace("**", "")
        text = re.sub(r"\[(Slide \d+)\]\([^)]*\)", r"\1", text)
        gap = re.match(r"^[-*]\s+Slide (\d+):?\s*" + WARN + r"\s*Needs (?:data|guidance):\s*\S", text)
        if gap:
            flagged.add(int(gap.group(1)))
        else:
            errors.append(f'Gaps: "{line[:50]}" should look like "- **Slide 2** {WARN} Needs data: ..."')
    return flagged


def check_values(body, value_count, errors):
    parts = re.split(r"^### +(.+?)\s*$", body, flags=re.M)
    values = list(zip(parts[1::2], parts[2::2]))
    if len(values) != value_count:
        errors.append(f"Tribal affiliation: expected {value_count} values, found {len(values)}")
    for name, text in values:
        paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
        if len(paragraphs) != 1:
            errors.append(f'Tribal affiliation "{name}": {len(paragraphs)} paragraphs (should be 1)')
        elif re.search(r"^\s*(?:[-*]|\d+\.)\s", paragraphs[0], re.M):
            errors.append(f'Tribal affiliation "{name}": use a paragraph, not a list')
        elif not re.search(r"\bslides?\s+\d", paragraphs[0], re.I):
            errors.append(f'Tribal affiliation "{name}": name at least one slide by number')


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("review")
    parser.add_argument("titles")
    parser.add_argument("--values", type=int, default=3, help="audience values given (default 3)")
    args = parser.parse_args()

    with open(args.review, encoding="utf-8") as f:
        sections = split_sections(f.read())
    with open(args.titles, encoding="utf-8") as f:
        rows = [[part.strip() for part in line.split(" | ", 1)] for line in f if line.strip()]
    titles = [row[0] for row in rows]
    descriptions = [row[1] if len(row) > 1 else "" for row in rows]

    errors = []
    if not titles:
        errors.append("titles.txt is empty")
    for number, description in enumerate(descriptions, 1):
        if not description:
            errors.append(f'titles.txt line {number}: write it as "Title | Description"')
    for number, title in enumerate(titles[1:], 2):
        count = len(words(title))
        if count > MAX_TITLE_WORDS:
            errors.append(f'Slide {number}: title "{title}" has {count} words (max {MAX_TITLE_WORDS})')
    missing = [name for name in SECTIONS if name not in sections]
    errors.extend(f'Missing section "## {name}"' for name in missing)
    if not missing and titles:
        marked = check_diagram(sections[SECTIONS[0]], titles, descriptions, errors)
        flagged = check_brief(sections[SECTIONS[0]], len(titles), errors)
        if marked != flagged:
            errors.append(
                f"Gaps differ: diagram marks slides {sorted(marked)}, gap list names slides {sorted(flagged)}"
            )
        check_values(sections[SECTIONS[1]], args.values, errors)

    if errors:
        print(f"{len(errors)} to fix:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"All checks passed: {len(titles)} slides, {len(flagged)} flagged, {args.values} values.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
