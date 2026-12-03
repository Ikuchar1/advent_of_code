#!/usr/bin/env python3
"""Set up one AoC day: Puzzle text, Input, Examples and the C# Part file.

Usage (from anywhere):
  python3 .claude/skills/grab-puzzle/fetch.py --day 4 --part 1 [--year 2026]
  python3 .claude/skills/grab-puzzle/fetch.py --convert page.html   # offline: print Markdown + Example pick

Python 3 standard library only. Never touches /answer.
Network etiquette: each URL is requested at most once per run, and only when the
local file is missing (Input is never re-downloaded). Requests carry a User-Agent.
"""

import argparse
import datetime
import re
import shutil
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
COOKIE_FILE = REPO / ".aoc-session"  # shared with aoc_tiles (symlinked as .aoc_tiles/session.cookie)
TEMPLATE = REPO / "templates" / "csharp" / "part.cs"
USER_AGENT = "github.com/Ikuchar1/advent_of_code by Ikuchar1"
SITE = "https://adventofcode.com"

COOKIE_HELP = f"""\
The AoC session cookie is missing or expired. To get it:
  1. Log in at {SITE} in your browser.
  2. Open DevTools (Cmd+Option+I) -> Application tab (Chrome) or Storage tab (Firefox/Safari)
     -> Cookies -> {SITE}.
  3. Copy the value of the cookie named `session` (a long hex string).
  4. Save it, on one line, to: {COOKIE_FILE}
     (gitignored; it expires after about 30 days, then repeat these steps).
  aoc_tiles reads the same cookie through a link: ln -s ../.aoc-session .aoc_tiles/session.cookie"""


# ---------- tiny DOM ----------

VOID = {"br", "hr", "img", "input", "meta", "link"}


class Node:
    def __init__(self, tag, attrs=None, parent=None):
        self.tag, self.attrs, self.parent, self.children = tag, dict(attrs or []), parent, []


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = self.cur = Node("root")

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.cur)
        self.cur.children.append(node)
        if tag not in VOID:
            self.cur = node

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def find_all(node, tag):
    out = []
    for c in node.children:
        if isinstance(c, Node):
            if c.tag == tag:
                out.append(c)
            out.extend(find_all(c, tag))
    return out


def text_of(node):
    if isinstance(node, str):
        return node
    return "".join(text_of(c) for c in node.children)


# ---------- HTML -> Markdown ----------

def inline(node):
    if isinstance(node, str):
        return re.sub(r"\s+", " ", node).replace("*", r"\*")
    tag = node.tag
    inner = "".join(inline(c) for c in node.children)
    if tag == "em":
        return f"**{inner.strip()}**" if inner.strip() else inner
    if tag == "code":
        raw = re.sub(r"\s+", " ", text_of(node))
        tick = "``" if "`" in raw else "`"
        code = f"{tick}{raw}{tick}"
        return f"**{code}**" if find_all(node, "em") else code
    if tag == "a":
        href = node.attrs.get("href", "")
        if href.startswith("/"):
            href = SITE + href
        return f"[{inner.strip()}]({href})" if href else inner
    if tag == "br":
        return "  \n"
    return inner  # span, s, etc: keep the text


def blocks(node, part_no, out):
    """Append Markdown blocks for node's children to out."""
    for c in node.children:
        if isinstance(c, str):
            if c.strip():
                out.append(inline(c).strip())
            continue
        if c.tag == "h2":
            title = text_of(c).strip().strip("-").strip()
            if part_no == 1:
                out.append(f"# {title}")
            out.append(f"## Part {part_no}")
        elif c.tag == "p":
            out.append("".join(inline(x) for x in c.children).strip())
        elif c.tag == "pre":
            body = text_of(c).rstrip("\n")
            out.append(f"```\n{body}\n```")
        elif c.tag in ("ul", "ol"):
            items = []
            for i, li in enumerate(x for x in c.children if isinstance(x, Node) and x.tag == "li"):
                bullet = "-" if c.tag == "ul" else f"{i + 1}."
                items.append(f"{bullet} " + "".join(inline(x) for x in li.children).strip())
            out.append("\n".join(items))
        else:
            blocks(c, part_no, out)


def articles_of(html):
    tb = TreeBuilder()
    tb.feed(html)
    return [a for a in find_all(tb.root, "article") if "day-desc" in a.attrs.get("class", "")]


def to_markdown(articles, url=""):
    out = []
    for i, art in enumerate(articles, start=1):
        blocks(art, i, out)
        if i == 1 and url:
            out.insert(1, f"<{url}>")
    return "\n\n".join(b for b in out if b) + "\n"


# ---------- Example picking ----------

def pre_candidates(article):
    """(index, text, sentence before) for each <pre> in reading order."""
    found, last_p = [], ""

    def walk(node):
        nonlocal last_p
        for c in node.children:
            if not isinstance(c, Node):
                continue
            if c.tag == "p":
                last_p = re.sub(r"\s+", " ", text_of(c)).strip()
            elif c.tag == "pre":
                found.append((len(found) + 1, text_of(c), last_p))
            else:
                walk(c)

    walk(article)
    return found


def pick_example(article, exclude=()):
    """First <pre> after a paragraph mentioning 'example', else the first <pre>."""
    cands = [c for c in pre_candidates(article) if c[1].strip() not in exclude]
    for c in cands:
        if "example" in c[2].lower():
            return c, len(cands)
    return (cands[0], len(cands)) if cands else (None, 0)


def describe(pick, total, label):
    idx, text, before = pick
    lines = text.rstrip("\n").splitlines()
    preview = "\n".join("    " + l for l in lines[:4]) + ("\n    ..." if len(lines) > 4 else "")
    return (f"{label}: picked code block {idx} of {total} ({len(lines)} lines), after the sentence:\n"
            f"    \"{before[-120:]}\"\n  First lines:\n{preview}")


# ---------- network ----------

def read_cookie():
    if not COOKIE_FILE.exists() or not COOKIE_FILE.read_text().strip():
        sys.exit(COOKIE_HELP)
    return COOKIE_FILE.read_text().strip()


def get(url, cookie):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Cookie": f"session={cookie}"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            sys.exit(f"404 for {url}: the Puzzle is not unlocked yet (or the day/year is wrong).")
        if e.code in (400, 500) and "input" in url:
            sys.exit(f"{e.code} for {url}.\n{COOKIE_HELP}")
        sys.exit(f"HTTP {e.code} for {url}")


def fetch_page(year, day, cookie):
    html = get(f"{SITE}/{year}/day/{day}", cookie)
    if "auth/login" in html and "auth/logout" not in html:
        sys.exit("The page loaded but you are not logged in.\n" + COOKIE_HELP)
    return html


# ---------- main flow ----------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--day", type=int)
    ap.add_argument("--part", type=int, choices=(1, 2))
    ap.add_argument("--year", type=int, default=datetime.date.today().year)
    ap.add_argument("--convert", metavar="HTML_FILE", help="offline: print Markdown and Example picks")
    a = ap.parse_args()

    if a.convert:
        arts = articles_of(Path(a.convert).read_text())
        print(to_markdown(arts, "https://example.invalid/day"))
        p1, n1 = pick_example(arts[0])
        print("---\n" + (describe(p1, n1, "example1") if p1 else "example1: no code block found"))
        if len(arts) > 1:
            p2, n2 = pick_example(arts[1], {c[1].strip() for c in pre_candidates(arts[0])})
            print(describe(p2, n2, "example2") if p2 else "example2: no new Example -> copy of example1")
        return

    if not a.day or not a.part:
        ap.error("--day and --part are required")

    dd = f"day{a.day:02d}"
    code_dir = REPO / str(a.year) / dd
    data_dir = REPO / "private" / str(a.year) / dd
    puzzle_md = data_dir / "puzzle.md"
    url = f"{SITE}/{a.year}/day/{a.day}"
    inp = data_dir / "input.txt"
    report = []

    # Fetch everything first, so a failure leaves no half-made folders.
    # Puzzle text: only if this Part is not saved yet. Input: once, never again.
    have = puzzle_md.read_text() if puzzle_md.exists() else ""
    ex2_missing = a.part == 2 and not (data_dir / "example2.txt").exists()
    need_page = f"## Part {a.part}" not in have or ex2_missing
    need_input = not inp.exists()
    cookie = read_cookie() if (need_page or need_input) else ""
    arts = None
    if need_page:
        arts = articles_of(fetch_page(a.year, a.day, cookie))
        if len(arts) < a.part:
            sys.exit("The page only shows Part 1. Solve Part 1 on the site first, then rerun.")
    input_text = get(f"{url}/input", cookie) if need_input else None

    code_dir.mkdir(parents=True, exist_ok=True)
    data_dir.mkdir(parents=True, exist_ok=True)
    if arts:
        puzzle_md.write_text(to_markdown(arts, url))
        report.append(f"Wrote {puzzle_md.relative_to(REPO)} ({len(arts)} part(s)).")
    else:
        report.append(f"puzzle.md already has Part {a.part}; not re-fetched.")
    if input_text is not None:
        inp.write_text(input_text)
        report.append(f"Downloaded {inp.relative_to(REPO)}.")
    else:
        report.append("input.txt already exists; not re-downloaded.")

    ex1, ex2 = data_dir / "example1.txt", data_dir / "example2.txt"
    if a.part == 1:
        if arts and not ex1.exists():
            pick, total = pick_example(arts[0])
            if pick:
                ex1.write_text(pick[1])
                report.append(describe(pick, total, "Wrote example1.txt"))
            else:
                report.append("No code block found for example1.txt; create it by hand.")
        part = code_dir / "part1.cs"
        if part.exists():
            report.append("part1.cs already exists; left as is.")
        else:
            # Fill in the real run command, e.g. "dotnet run 2026/day01/part1.cs".
            rel = part.relative_to(REPO).as_posix()
            part.write_text(TEMPLATE.read_text().replace("{{PATH}}", rel))
            report.append(f"Created {part.relative_to(REPO)} from the template.")
    else:
        if arts and not ex2.exists():
            seen = {c[1].strip() for c in pre_candidates(arts[0])}
            pick, total = pick_example(arts[1], seen)
            if pick and "example" in pick[2].lower():
                ex2.write_text(pick[1])
                report.append(describe(pick, total, "Wrote example2.txt"))
            elif ex1.exists():
                shutil.copyfile(ex1, ex2)
                report.append("No new Example in Part 2; example2.txt is a copy of example1.txt.")
        p1, p2 = code_dir / "part1.cs", code_dir / "part2.cs"
        if p2.exists():
            report.append("part2.cs already exists; left as is.")
        elif p1.exists():
            # Exact copy of part1.cs, except the run command in the comments points at part2.cs.
            rel1, rel2 = p1.relative_to(REPO).as_posix(), p2.relative_to(REPO).as_posix()
            p2.write_text(p1.read_text().replace(f"dotnet run {rel1}", f"dotnet run {rel2}"))
            report.append(f"Copied part1.cs -> {p2.relative_to(REPO)} (its `example` run reads example2.txt automatically).")
        else:
            report.append("No part1.cs to copy; part2.cs not created.")

    print("\n".join(report))


if __name__ == "__main__":
    main()
