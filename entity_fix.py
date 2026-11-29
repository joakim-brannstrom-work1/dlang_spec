#!/usr/bin/env python3
"""Rebuild the entity list in entity.md as proper markdown tables.

The pandoc conversion flattened the first entity table into paragraph runs
and placed each section heading after its table. Re-parse from the original
(kept in tmp2/dropped/entity.md) and restore heading/table order.
"""
import re

src = open("tmp2/dropped/entity.md", encoding="utf-8").read()
lines = src.split("\n")

start = next(i for i, l in enumerate(lines) if l.strip() == "**Name**")
tab_start = next(i for i, l in enumerate(lines) if l.lstrip().startswith("| **Name**"))
end = next(i for i, l in enumerate(lines) if '<div style="clear:both">' in l)


def inline_code(s):
    return re.sub(r'<span\s+class="d_inlinecode[^"]*">(.*?)</span>',
                  lambda m: "`" + re.sub(r"\s+", " ", m.group(1)).strip() + "`",
                  s, flags=re.S)


# --- flattened part -> rows ---
flat = re.sub(r"</?div[^>]*>", "\n", inline_code("\n".join(lines[start:tab_start])))
fl = [re.sub(r"\s+", " ", l).strip() for l in flat.split("\n")]
fl = [l for l in fl if l]

rows = []
name_re = re.compile(r"^`([A-Za-z][A-Za-z0-9]*)`$")
for l in fl:
    if l in ("**Name**", "**Value**", "**Glyph**"):
        continue
    m = name_re.match(l)
    if m:
        rows.append([m.group(1), "", ""])
        continue
    if not rows:
        continue
    if rows[-1][1] == "" and re.fullmatch(r"\d+", l):
        rows[-1][1] = l
    else:
        rows[-1][2] = (rows[-1][2] + " " + l).strip()

# --- pipe-table part: keep, move each trailing section heading above its table ---
tail = lines[tab_start:end]
blocks = []  # ('h', text) or ('t', [lines])
for l in tail:
    s = re.sub(r"\s+", " ", inline_code(l).strip())
    if not s or s.startswith("<div") or s == "</div>":
        continue
    if s.startswith("[") and s.endswith(")") and "../spec/" in s:
        continue  # prev/next page navigation links
    if s in ("Latin-1 (ISO-8859-1) Entities", "Symbols and Greek letter entities"):
        blocks.append(("h", s))
        continue
    if s.startswith("|"):
        if blocks and blocks[-1][0] == "t":
            blocks[-1][1].append(s)
        else:
            blocks.append(("t", [s]))
    else:
        blocks.append(("p", s))

# a heading directly after a table block labels that table: move it before it
out_tail = []
for idx, (kind, val) in enumerate(blocks):
    if kind == "h" and idx > 0 and blocks[idx - 1][0] == "t":
        # insert before the preceding table: find it in out_tail
        for j in range(len(out_tail) - 1, -1, -1):
            if out_tail[j].startswith("|") and not out_tail[j].startswith("|--"):
                # walk back to the start of this table block
                k = j
                while k > 0 and out_tail[k - 1].startswith("|"):
                    k -= 1
                out_tail[k:k] = ["", "## " + val, ""]
                break
    elif kind == "h":
        out_tail.extend(["", "## " + val, ""])
    elif kind == "t":
        if out_tail and out_tail[-1] != "":
            out_tail.append("")
        out_tail.extend(val)
        out_tail.append("")
    else:  # paragraph
        out_tail.extend(["", val, ""])

out = []
out.append("# Named Character Entities\n")
out.append("``` bnf\nNamedCharacterEntity:\n    & Identifier ;\n```\n")
out.append(
    "The full list of named character entities from the [HTML 5\n"
    "Spec](https://w3.org/TR/html5/syntax.html#named-character-references) is\n"
    "supported. Named entities which contain multiple code points can only be\n"
    "used in string literals, not in character literals, since they do not\n"
    "fit in any character type. Below is a *partial* list of the named\n"
    "character entities.\n")
out.append(
    "**Note:** Not all glyphs will display properly in the **Glyph** column\n"
    "in all browsers.\n")
out.append("| Name | Value | Glyph |")
out.append("|------|-------|-------|")
for name, value, glyph in rows:
    glyph = glyph.replace("|", "\\|").strip()
    out.append(f"| `{name}` | {value} | {glyph} |")
out.extend(out_tail)

text = "\n".join(out).rstrip() + "\n"
open("dropped/entity.md", "w", encoding="utf-8").write(text)
print(f"entity.md rebuilt: {len(rows)} flat entities + pipe tables, {len(text)} bytes")
