"""Keep the website's text in Markdown files under content/, one per page.

    python tools/site_text.py extract   # (re)write content/*.md from the current HTML
    python tools/site_text.py apply     # write the text in content/*.md back into the HTML

`apply` runs automatically at the end of tools/build_pages.py, so the Markdown is the
source of truth for the text. The page layout (sections, boxes, charts) stays in the HTML.

In a content file, each block of text sits under a marker such as  <!-- @12 h2 -->.
Edit the text, keep the markers. **bold**, *italic* and [link text](page.html) work;
raw HTML also works. The site nav is shared and lives in tools/build_pages.py.
If you change a page's structure (add or remove a box or a paragraph), run `extract`
afterwards so the markers line up again; `apply` refuses to run while they don't.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
INLINE = {"a", "strong", "em", "b", "i", "br", "span", "sup", "sub", "small", "code", "abbr", "mark", "u", "s", "wbr", "img"}
SKIP = {"script", "style", "svg", "head", "header", "noscript", "template", "pre", "textarea", "select"}
VOID = {"br", "img", "meta", "link", "input", "hr", "source", "wbr", "area", "base", "col", "embed", "param", "track"}
MARK = re.compile(r"^<!-- @(\S+)(?: (\S+))? -->\s*$")


class Node:
    def __init__(self, tag, s, e, parent):
        self.tag, self.s, self.e, self.parent = tag, s, e, parent  # s..e: the start tag
        self.cs = self.ce = None  # close tag span
        self.kids = []


class Tree(HTMLParser):
    def __init__(self, src):
        super().__init__(convert_charrefs=False)
        self.src = src
        self.lines = [0]
        for m in re.finditer("\n", src):
            self.lines.append(m.end())
        self.root = Node("#root", 0, 0, None)
        self.stack = [self.root]
        self.feed(src)
        self.close()

    def off(self):
        ln, col = self.getpos()
        return self.lines[ln - 1] + col

    def handle_starttag(self, tag, attrs):
        s = self.off()
        n = Node(tag, s, s + len(self.get_starttag_text()), self.stack[-1])
        self.stack[-1].kids.append(n)
        if tag not in VOID:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        s = self.off()
        self.stack[-1].kids.append(Node(tag, s, s + len(self.get_starttag_text()), self.stack[-1]))

    def handle_endtag(self, tag):
        if not any(n.tag == tag for n in self.stack[1:]):
            return
        s = self.off()
        while True:
            n = self.stack.pop()
            n.cs, n.ce = s, self.src.index(">", s) + 1
            if n.tag == tag:
                break


def all_inline(n):
    return all(k.tag in INLINE and all_inline(k) for k in n.kids)


def norm(h):
    return re.sub(r"\s+", " ", h).strip()


def blocks(src):
    """Text blocks in document order: (tag, inner_start, inner_end)."""
    out = []

    def walk(n):
        if n.tag in SKIP:
            return
        if n.tag != "#root" and n.tag not in INLINE and n.cs is not None and all_inline(n):
            inner = src[n.e:n.cs]
            if re.sub(r"<[^>]+>", "", inner).strip():
                out.append((n.tag, n.e, n.cs))
            return
        for k in n.kids:
            walk(k)

    walk(Tree(src).root)
    return out


def md_to_html(t):
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\*\w])\*(?![\s\*])(.+?)(?<!\s)\*(?![\*\w])", r"<em>\1</em>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)
    return t


def html_to_md(h):
    h = norm(h)
    m = re.sub(r"<strong>([^<*]+)</strong>", r"**\1**", h)
    m = re.sub(r"<em>([^<*]+)</em>", r"*\1*", m)
    m = re.sub(r'<a href="([^"\s)]+)">([^<\[\]]+)</a>', r"[\2](\1)", m)
    return m if md_to_html(m) == h else h


META = {"title": r"(<title>)(.*?)(</title>)",
        "description": r'(<meta name="description" content=")(.*?)(">)'}


def extract():
    CONTENT.mkdir(exist_ok=True)
    for f in sorted(ROOT.glob("*.html")):
        src = f.read_text(encoding="utf-8")
        parts = [f"# {f.name}\n\n<!-- Edit the text under each marker; keep the markers. "
                 "**bold**, *italic* and [text](link) work. Then run: python tools/build_pages.py -->\n"]
        for k, rx in META.items():
            m = re.search(rx, src, re.S)
            if m:
                parts.append(f"<!-- @{k} -->\n{m.group(2).strip()}\n")
        for i, (tag, a, b) in enumerate(blocks(src), 1):
            if tag in ("h1", "h2"):
                parts.append("")
            parts.append(f"<!-- @{i} {tag} -->\n{html_to_md(src[a:b])}\n")
        (CONTENT / (f.stem + ".md")).write_text("\n".join(parts), encoding="utf-8")
        print(f"content/{f.stem}.md")


def read_md(p):
    items, cur = {}, None
    for line in p.read_text(encoding="utf-8").splitlines():
        m = MARK.match(line)
        if m:
            cur = m.group(1)
            items[cur] = {"tag": m.group(2), "lines": []}
        elif cur:
            items[cur]["lines"].append(line.strip())
    return {k: (v["tag"], " ".join(x for x in v["lines"] if x)) for k, v in items.items()}


def apply():
    if not CONTENT.exists():
        return
    bad = []
    for p in sorted(CONTENT.glob("*.md")):
        f = ROOT / (p.stem + ".html")
        if not f.exists():
            continue
        src = f.read_text(encoding="utf-8")
        md = read_md(p)
        bl = blocks(src)
        nums = [k for k in md if k.isdigit()]
        if len(nums) != len(bl) or any(md[str(i)][0] != t for i, (t, _, _) in enumerate(bl, 1)):
            bad.append(p.name)
            continue
        edits = []
        for i, (t, a, b) in enumerate(bl, 1):
            new = md_to_html(md[str(i)][1])
            if new != norm(src[a:b]):
                edits.append((a, b, new))
        for k, rx in META.items():
            m = re.search(rx, src, re.S)
            if m and k in md and md[k][1] != m.group(2).strip():
                edits.append((m.start(2), m.end(2), md[k][1]))
        for a, b, new in sorted(edits, reverse=True):
            src = src[:a] + new + src[b:]
        if edits:
            f.write_text(src, encoding="utf-8")
            print(f"{f.name}: {len(edits)} text change(s)")
    if bad:
        sys.exit("The page structure changed, so these text files no longer line up: " + ", ".join(bad)
                 + "\nCopy your edits aside, run `python tools/site_text.py extract`, and re-apply them.")


if __name__ == "__main__":
    {"extract": extract, "apply": apply}[sys.argv[1] if len(sys.argv) > 1 else "apply"]()
