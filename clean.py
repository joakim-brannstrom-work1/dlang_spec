#!/usr/bin/env python3
"""Clean pandoc-converted dlang.org spec markdown files.

Removes site chrome (header nav, subnav, tools box, copyright footer),
blankline spacers, per-page 'Contents' quickindex, permalink anchors,
styling spans (converted to backticks where they mark inline code),
raw anchors converted to markdown links, and normalizes whitespace.
Code fences are never touched.
"""
import re
import sys

# Div classes whose WHOLE block is junk (dropped with content)
DROP_CLASSES = ("blankline", "page-contents quickindex", "page-contents-header")
# Div classes whose wrapper is junk but content is kept
UNWRAP_CLASSES = ("runnable-examples", "spec-boxes", "note", "panel", "keyval", "val")


def div_class(line):
    s = line.strip()
    m = re.match(r'<div class="([^"]*)"[^>]*>$', s)
    if m:
        return m.group(1)
    m = re.match(r'<div id="([^"]*)"[^>]*>$', s)
    if m:
        return "#" + m.group(1)
    if re.match(r'<div style="[^"]*">$', s):
        return "@style"
    return None


def find_block_end(lines, start):
    """Return index just past the matching </div> for the div opened at start."""
    depth = 0
    for i in range(start, len(lines)):
        stripped = lines[i].strip()
        if stripped.startswith("<div"):
            depth += 1
        if stripped == "</div>":
            depth -= 1
            if depth <= 0:
                return i + 1
    return len(lines)


def fix_markup(seg):
    """Apply regex fixes to a chunk of non-fence text."""
    # inline-code spans -> backticks (unescape pandoc escapes inside)
    def code_span(m):
        inner = re.sub(r"\s+", " ", m.group(1)).strip()
        inner = (inner.replace("\\_", "_").replace("\\*", "*")
                 .replace("\\[", "[").replace("\\]", "]")
                 .replace("\\<", "<").replace("\\>", ">")
                 .replace("\\|", "|"))
        return "`" + inner + "`"
    seg = re.sub(r'<span\s+class="d_(?:inlinecode|keyword)[^"]*">(.*?)</span>',
                 code_span, seg, flags=re.S)
    # Deprecated: key span -> bold
    seg = re.sub(r'<span\s+class="key keyDeprecated">(.*?)</span>',
                 lambda m: "**" + re.sub(r"\s+", " ", m.group(1)).strip() + "**",
                 seg, flags=re.S)
    # permalink anchors around headings -> keep text
    seg = re.sub(r'<a\s[^>]*class="anchor"[^>]*>(.*?)</a>',
                 lambda m: re.sub(r"\s+", " ", m.group(1)).strip(), seg, flags=re.S)
    # malformed phobos anchor attribute
    seg = seg.replace(' data-"="">', ">")
    # simple raw anchors -> markdown links
    seg = re.sub(r'<a\s+href="([^"]*)"[^>]*>(.*?)</a>',
                 lambda m: "[" + re.sub(r"\s+", " ", m.group(2)).strip() + "](" +
                           m.group(1) + ")", seg, flags=re.S)
    # stray div closer inside HTML table cells
    seg = seg.replace("</div></td>", "</td>")
    # raw HTML d_code pre block -> fenced code block
    def pre_block(m):
        code = m.group(1)
        for ent, ch in (("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"),
                        ("&#10;", "\n"), ("&quot;", '"')):
            code = code.replace(ent, ch)
        return "``` d_code\n" + code.strip("\n") + "\n```"
    seg = re.sub(r'<pre\s+class="d_code[^"]*"><code>(.*?)</code></pre>',
                 pre_block, seg, flags=re.S)
    # remaining spans: unwrap
    seg = re.sub(r"<span[^>]*>", "", seg)
    seg = seg.replace("</span>", "")
    return seg


def clean(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    text = text.replace("\x00", "")
    lines = text.split("\n")

    # 1. Cut site header: everything up to and including <div id="content" ...>
    for i, l in enumerate(lines):
        if 'id="content"' in l:
            lines = lines[i + 1:]
            break

    # 2. Cut the "tools" block (Report a bug / Improve this page)
    for i, l in enumerate(lines):
        if 'id="tools"' in l:
            end = find_block_end(lines, i)
            lines = lines[:i] + lines[end:]
            break

    # 3. Cut footer: <div style="clear:both"> ... copyright ... EOF
    for i, l in enumerate(lines):
        if 'id="copyright"' in l:
            start = i
            for j in range(i - 1, max(0, i - 10), -1):
                if '<div style="clear:both">' in lines[j]:
                    start = j
                    break
            lines = lines[:start]
            break

    # 4. Fence-aware structural pass
    out = []
    i = 0
    in_fence = False
    while i < len(lines):
        l = lines[i]
        if l.strip().startswith("```"):
            in_fence = not in_fence
            out.append(l)
            i += 1
            continue
        if not in_fence:
            cls = div_class(l)
            if cls is not None:
                end = find_block_end(lines, i)
                if cls == "@style" or any(cls == d or cls.startswith(d + " ")
                                          for d in DROP_CLASSES):
                    i = end  # drop whole block
                    continue
                if any(cls.startswith(u) for u in UNWRAP_CLASSES):
                    i += 1  # drop opening line, keep inner content
                    continue
            if l.strip() == "</div>":
                i += 1
                continue
        out.append(l)
        i += 1

    # 5. Regex passes per non-fence region (line-based fence state machine)
    result = []
    buf = []
    in_fence = False

    def flush():
        if buf:
            result.append(fix_markup("\n".join(buf)))
            buf.clear()

    for l in out:
        if l.strip().startswith("```"):
            flush()
            result.append(l)
            in_fence = not in_fence
        elif in_fence:
            result.append(l)
        else:
            buf.append(l)
    flush()
    text = "\n".join(result)

    # 6. Whitespace normalization
    lines = [l.rstrip() for l in text.split("\n")]
    out2 = []
    prev_blank = False
    started = False
    for l in lines:
        blank = (l.strip() == "")
        if blank:
            if prev_blank or not started:
                continue
            out2.append("")
            prev_blank = True
        else:
            out2.append(l)
            prev_blank = False
            started = True
    while out2 and out2[-1] == "":
        out2.pop()
    return "\n".join(out2) + "\n"


if __name__ == "__main__":
    for p in sys.argv[1:]:
        cleaned = clean(p)
        with open(p, "w", encoding="utf-8") as f:
            f.write(cleaned)
        print(f"cleaned {p}: {len(cleaned)} bytes")
