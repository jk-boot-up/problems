"""Renders the HOW_TO_RUN guides as Markdown, HTML and PDF.

A guide is written once, as a list of blocks: ("h1" | "h2" | "p", text), ("list", [text, ...]) or ("sh" | "java" | "out", code).
Texts may contain `code`, **bold** and [links](target). The PDF writer uses only the standard fonts of every PDF reader,
so it needs no library, and the files stay at a few kilobytes.
"""
import html
import re
import zlib

INLINE = re.compile(r"`([^`]+)`|\*\*([^*]+)\*\*|\[([^\]]+)\]\(([^)]+)\)")


# ---------------------------------------------------------------- Markdown and HTML

def to_md(blocks):
    out = []
    for kind, body in blocks:
        if kind == "list":
            out.append("\n".join(f"* {t}" for t in body))
        elif kind in ("h1", "h2"):
            out.append("#" * int(kind[1]) + " " + body)
        elif kind == "p":
            out.append(body)
        else:
            out.append(f"```{ {'sh': 'bash', 'java': 'java', 'out': 'text'}[kind]}\n{body}\n```")
    return "\n\n".join(out)


STYLE = """:root{color-scheme:light dark;--bg:#fff;--fg:#1d2433;--soft:#5b6579;--line:#d9dfeb;--code:#f2f5fb;--accent:#3257d6}
@media(prefers-color-scheme:dark){:root{--bg:#0f1524;--fg:#e6eaf4;--soft:#9aa6bd;--line:#2b3550;--code:#1a2338;--accent:#8aa5ff}}
body{margin:0 auto;padding:2rem 1.2rem 4rem;max-width:46rem;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,sans-serif}
h1{font-size:1.7rem;line-height:1.25}h2{margin-top:2.2rem;padding-top:1rem;border-top:1px solid var(--line);font-size:1.2rem}
code,pre{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.9em;background:var(--code);border-radius:6px}
code{padding:.1em .35em}pre{padding:.8rem 1rem;overflow-x:auto;border:1px solid var(--line);line-height:1.5}pre code{padding:0;font-size:1em}
pre.sh{border-left:4px solid var(--accent)}a{color:var(--accent)}.formats{color:var(--soft)}
@media print{:root{color-scheme:light}pre{white-space:pre-wrap}}"""


def inline_html(t):
    def one(m):
        if m[1]:
            return f"<code>{html.escape(m[1])}</code>"
        if m[2]:
            return f"<strong>{inline_html(m[2])}</strong>"
        return f'<a href="{html.escape(m[4])}">{inline_html(m[3])}</a>'
    out, at = [], 0
    for m in INLINE.finditer(t):
        out += [html.escape(t[at:m.start()], quote=False), one(m)]
        at = m.end()
    return "".join(out) + html.escape(t[at:], quote=False)


def to_html(blocks):
    title = next(b for k, b in blocks if k == "h1")
    out = []
    for kind, body in blocks:
        if kind == "list":
            out.append("<ul>\n" + "\n".join(f"<li>{inline_html(t)}</li>" for t in body) + "\n</ul>")
        elif kind in ("h1", "h2", "p"):
            out.append(f"<{kind}>{inline_html(body)}</{kind}>")
        else:
            out.append(f'<pre class="{kind}"><code>{html.escape(body, quote=False)}</code></pre>')
        if kind == "h1":
            out.append('<p class="formats">Also as <a href="HOW_TO_RUN.pdf">PDF</a> and <a href="HOW_TO_RUN.md">Markdown</a></p>')
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f"<title>{html.escape(title)}</title>\n<style>\n{STYLE}\n</style>\n</head>\n<body>\n" + "\n".join(out) + "\n</body>\n</html>")


# ---------------------------------------------------------------- PDF

HELVETICA = [int(w) for w in (  # widths of the characters 32 to 126, in thousandths of the font size
    "278 278 355 556 556 889 667 191 333 333 389 584 278 333 278 278 556 556 556 556 556 556 556 556 556 556 278 278 584 584 584 556 "
    "1015 667 667 722 722 667 611 778 722 278 500 667 556 833 722 778 667 778 722 667 611 722 667 944 667 667 611 278 278 278 469 556 "
    "333 556 556 500 556 556 278 556 556 222 222 500 222 833 556 556 556 556 333 500 278 556 500 722 500 500 500 334 260 334 584").split()]
WIDTH, HEIGHT, MARGIN = 595, 842, 54
FONTS = {"text": "F1", "bold": "F2", "code": "F3"}


def encode(t):
    """The bytes of a text in the encoding of the PDF fonts. Fails for characters that they do not have."""
    return t.replace("\u2212", "-").encode("cp1252")


def text_width(t, font, size):
    if font == "code":
        return 0.6 * size * len(t)
    w = sum(HELVETICA[ord(c) - 32] if 32 <= ord(c) < 127 else 1000 if c in "—…" else 600 for c in t)
    return w * size / 1000 * (1.08 if font == "bold" else 1)


def literal(t):
    return b"(" + re.sub(rb"([()\\])", rb"\\\1", encode(t)) + b")"


def runs(t, font="text"):
    """Splits a text with inline marks into (font, text)."""
    out, at = [], 0
    for m in INLINE.finditer(t):
        out.append((font, t[at:m.start()]))
        out += [("code", m[1])] if m[1] else runs(m[2], "bold") if m[2] else runs(m[3], font)
        at = m.end()
    return [r for r in out + [(font, t[at:])] if r[1]]


def wrap(t, size, width, font="text"):
    """The lines of a paragraph; each line is a list of (font, text)."""
    lines, line, used = [], [], 0
    for f, part in runs(t, font):
        s = size * 0.93 if f == "code" else size
        for word in re.findall(r"\s+|\S+", part):
            w = text_width(word, f, s)
            if used + w > width and used > 0 and not word.isspace():
                lines.append(line)
                line, used = [], 0
            if word.isspace() and not line:
                continue
            line.append((f, word))
            used += w
    return lines + [line] if line else lines


class Pages:
    def __init__(self):
        self.pages, self.y = [[]], HEIGHT - MARGIN

    def room(self, height):
        """Starts a new page if less than this height is left."""
        if self.y - height < MARGIN:
            self.pages.append([])
            self.y = HEIGHT - MARGIN

    def line(self, x, parts, size, leading, color=b"0.11 0.14 0.2"):
        self.room(leading)
        self.y -= leading
        ops = b"".join(b"/%s %.2f Tf %s Tj " % (FONTS[f].encode(), size * 0.93 if f == "code" and len(parts) > 1 else size, literal(t)) for f, t in parts)
        self.pages[-1].append(b"BT %s rg %.2f %.2f Td %sET" % (color, x, self.y + leading * 0.28, ops))

    def code(self, text, accent):
        size, leading, rows = 8.5, 12, []
        columns = int((WIDTH - 2 * MARGIN - 20) / (0.6 * size))
        for row in text.split("\n"):
            rows += [row[i:i + columns] for i in range(0, len(row), columns)] or [""]
        self.room(min(len(rows), 6) * leading + 12)
        while rows:
            fit = max(1, int((self.y - MARGIN - 12) / leading))
            now, rows = rows[:fit], rows[fit:]
            box = len(now) * leading + 10
            self.pages[-1].append(b"0.95 0.96 0.985 rg %d %.2f %d %.2f re f" % (MARGIN, self.y - box, WIDTH - 2 * MARGIN, box))
            if accent:
                self.pages[-1].append(b"0.2 0.34 0.84 rg %d %.2f 3 %.2f re f" % (MARGIN, self.y - box, box))
            self.y -= 5
            for row in now:
                self.line(MARGIN + 11, [("code", row)], size, leading)
            self.y -= 5
            if rows:
                self.pages.append([])
                self.y = HEIGHT - MARGIN
        self.y -= 8


def to_pdf(blocks):
    doc, width = Pages(), WIDTH - 2 * MARGIN
    for kind, body in blocks:
        if kind == "h1":
            for line in wrap(body, 18, width, "bold"):
                doc.line(MARGIN, line, 18, 24)
            doc.y -= 6
        elif kind == "h2":
            doc.room(90)  # keep a heading together with what follows
            doc.y -= 8
            doc.line(MARGIN, [("bold", body)], 13, 20, b"0.2 0.34 0.84")
            doc.y -= 3
        elif kind == "p":
            for line in wrap(body, 10.5, width):
                doc.line(MARGIN, line, 10.5, 15)
            doc.y -= 5
        elif kind == "list":
            for item in body:
                for i, line in enumerate(wrap(item, 10.5, width - 14)):
                    if i == 0:
                        doc.room(15)
                        doc.pages[-1].append(b"BT 0.2 0.34 0.84 rg /F1 10.5 Tf %d %.2f Td (\x95) Tj ET" % (MARGIN + 2, doc.y - 15 * 0.72))
                    doc.line(MARGIN + 14, line, 10.5, 15)
                doc.y -= 2
            doc.y -= 4
        else:
            doc.code(body, kind == "sh")

    title = next(b for k, b in blocks if k == "h1")
    count = len(doc.pages)
    objects = [b"<< /Type /Catalog /Pages 2 0 R /Lang (en) >>",
               b"<< /Type /Pages /Count %d /Kids [%s] >>" % (count, b" ".join(b"%d 0 R" % (7 + 2 * i) for i in range(count)))]
    objects += [b"<< /Type /Font /Subtype /Type1 /BaseFont /%s /Encoding /WinAnsiEncoding >>" % f for f in (b"Helvetica", b"Helvetica-Bold", b"Courier")]
    objects.append(b"<< /Title %s >>" % literal(title))
    for i, ops in enumerate(doc.pages):
        foot = f"Page {i + 1} of {count}"
        ops.append(b"BT 0.4 0.45 0.55 rg /F1 8.5 Tf %.2f 30 Td %s Tj ET" % (WIDTH - MARGIN - text_width(foot, "text", 8.5), literal(foot)))
        data = zlib.compress(b"\n".join(ops), 9)
        objects.append(b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %d %d] /Resources << /Font << /F1 3 0 R /F2 4 0 R /F3 5 0 R >> >> /Contents %d 0 R >>" % (WIDTH, HEIGHT, 8 + 2 * i))
        objects.append(b"<< /Length %d /Filter /FlateDecode >>\nstream\n%s\nendstream" % (len(data), data))
    out, offsets = b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n", []
    for i, o in enumerate(objects, 1):
        offsets.append(len(out))
        out += b"%d 0 obj\n%s\nendobj\n" % (i, o)
    xref = b"".join(b"%010d 00000 n \n" % o for o in offsets)
    return out + (b"xref\n0 %d\n0000000000 65535 f \n%strailer\n<< /Size %d /Root 1 0 R /Info 6 0 R >>\nstartxref\n%d\n%%%%EOF\n"
                  % (len(objects) + 1, xref, len(objects) + 1, len(out)))


def files(blocks):
    return {"HOW_TO_RUN.md": to_md(blocks), "HOW_TO_RUN.html": to_html(blocks), "HOW_TO_RUN.pdf": to_pdf(blocks)}
