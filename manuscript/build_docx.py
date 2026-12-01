"""Build the TLCR submission Word files from the filled Markdown (run fill_values.py first):
  out/Manuscript.docx         title page block, abstract, main text, footnote, references, tables (each on a new page),
                              figure legends; Times New Roman 12 pt, double spacing, continuous line numbers, page numbers
  out/Supplementary_material.docx   (from supplement_filled.md)
  out/TRIPOD_AI_checklist.docx      (from TRIPOD_AI_checklist.md)
out/ is git-ignored. usage: PYTHONPATH=../pylib ~/paper_fm/venv/bin/python manuscript/build_docx.py"""
import os, re
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
H = os.path.dirname(os.path.abspath(__file__)); OUT = f"{H}/out"; os.makedirs(OUT, exist_ok=True); FONT = "Times New Roman"


def base(doc, spacing=2.0, line_numbers=True):
    st = doc.styles["Normal"]; st.font.name = FONT; st.font.size = Pt(12); st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    pf = st.paragraph_format; pf.line_spacing = spacing; pf.space_after = Pt(0); pf.space_before = Pt(0)
    for s in doc.sections:
        s.page_height, s.page_width = Cm(29.7), Cm(21.0); s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2.5)
        if line_numbers:
            ln = OxmlElement("w:lnNumType"); ln.set(qn("w:countBy"), "1"); ln.set(qn("w:restart"), "continuous"); ln.set(qn("w:distance"), "283")
            s._sectPr.find(qn("w:pgMar")).addnext(ln)
        fp = s.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = fp.add_run()
        f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin"); it = OxmlElement("w:instrText"); it.text = "PAGE"
        f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end"); r._r.extend([f1, it, f2])
    cp = doc.core_properties; cp.author = "Quang-Tuyen Lai"; cp.last_modified_by = ""; cp.comments = ""


TOK = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|\^[^^\s]+\^|~[^~\s]+~)")
def runs(p, text, size=None, bold=False):
    for part in TOK.split(text):
        if not part: continue
        if part.startswith("**"): r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("*") and len(part) > 2: r = p.add_run(part[1:-1]); r.italic = True; r.bold = bold
        elif part.startswith("^"): r = p.add_run(part[1:-1]); r.font.superscript = True
        elif part.startswith("~"): r = p.add_run(part[1:-1]); r.font.subscript = True
        else: r = p.add_run(part); r.bold = bold
        if size: r.font.size = Pt(size)


def para(doc, text, bold=False, size=None, align=None, keep=False, indent=False):
    p = doc.add_paragraph(); runs(p, text, size, bold)
    if align is not None: p.alignment = align
    if keep: p.paragraph_format.keep_with_next = True
    if indent: p.paragraph_format.first_line_indent = Cm(0.75)
    return p


def heading(doc, text, level):
    p = doc.add_paragraph(); r = p.add_run(text); r.bold = True; r.italic = level == 3; r.font.size = Pt(14 if level == 1 else 12)
    p.paragraph_format.space_before = Pt(6); p.paragraph_format.keep_with_next = True; return p


def page_break(doc): doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def table(doc, rows, notes, size=9):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows if not re.match(r"^\|\s*:?-", r)]
    nc = len(cells[0]); tb = doc.add_table(rows=len(cells), cols=nc); tb.alignment = WD_TABLE_ALIGNMENT.CENTER; tb.autofit = False
    for i, row in enumerate(cells):
        for j in range(nc):
            p = tb.cell(i, j).paragraphs[0]; p.paragraph_format.line_spacing = 1.0; runs(p, row[j] if j < len(row) else "", size, bold=i == 0)
    tot = 16.0; L = [max(len(re.sub(r"[*^]", "", r[j])) if j < len(r) else 1 for r in cells) ** 0.6 + 1 for j in range(nc)]; ws = [tot * x / sum(L) for x in L]
    for row in tb.rows:
        for c, w in zip(row.cells, ws): c.width = Cm(w)
    for gc, w in zip(tb._tbl.tblGrid.findall(qn("w:gridCol")), ws): gc.set(qn("w:w"), str(int(w / 2.54 * 1440)))
    b = OxmlElement("w:tblBorders")
    for edge, val in (("top", "single"), ("bottom", "single"), ("insideH", "nil"), ("insideV", "nil"), ("left", "nil"), ("right", "nil")):
        e = OxmlElement(f"w:{edge}"); e.set(qn("w:val"), val); e.set(qn("w:sz"), "6"); b.append(e)
    tb._tbl.tblPr.append(b)
    for c in tb.rows[0].cells:
        tcPr = c._tc.get_or_add_tcPr(); bb = OxmlElement("w:tcBorders"); e = OxmlElement("w:bottom"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "6"); bb.append(e); tcPr.append(bb)
    for n in notes:
        p = doc.add_paragraph(); p.paragraph_format.line_spacing = 1.0; runs(p, n, 10)


def blocks(lines):
    i = 0
    while i < len(lines):
        l = lines[i]
        if not l.strip() or l.strip() == "---": i += 1; continue
        if l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"): rows.append(lines[i]); i += 1
            notes = []
            while i + 1 < len(lines) and not lines[i].strip() and lines[i + 1].strip() and not lines[i + 1].startswith(("#", "|", "**Table", "**Figure", "---")):
                notes.append(lines[i + 1]); i += 2
            yield "table", (rows, notes); continue
        yield "line", l; i += 1


def manuscript():
    md = open(f"{H}/manuscript_filled.md").read(); body, _, refs = md.partition("<!--REFERENCES-->")
    main, _, rest = body.partition("## Tables"); tables, _, legends = rest.partition("## Figure legends")
    d = Document(); base(d); first = True
    for kind, x in blocks(main.split("\n")):
        if kind == "table": table(d, *x); continue
        l = x
        if l.startswith("# "):
            if first: para(d, l[2:], bold=True, size=14); first = False
            else: heading(d, l[2:], 1)
            continue
        if l.startswith("## "):
            if l[3:] == "Abstract": page_break(d)
            heading(d, l[3:], 1 if l[3:] in ("Abstract", "Introduction", "Methods", "Results", "Discussion", "Conclusions", "Acknowledgments", "Footnote") else 2); continue
        if l.startswith("### "): heading(d, l[4:], 3); continue
        para(d, l)
    page_break(d); heading(d, "References", 1)
    for r in [x for x in refs.strip().split("\n") if x.strip()]:
        p = d.add_paragraph(); p.paragraph_format.left_indent = Cm(0.75); p.paragraph_format.first_line_indent = Cm(-0.75); runs(p, r)
    for kind, x in blocks(tables.split("\n")):
        if kind == "table": table(d, *x); continue
        if x.startswith("**Table"): page_break(d); para(d, x, keep=True)
        else: para(d, x)
    page_break(d); heading(d, "Figure legends", 1)
    for kind, x in blocks(legends.split("\n")):
        if kind == "line": para(d, x).paragraph_format.space_after = Pt(6)
    d.save(f"{OUT}/Manuscript.docx")


def simple(src, dst, spacing=1.5, size=None):
    if not os.path.exists(f"{H}/{src}"): return
    d = Document(); base(d, spacing, line_numbers=False)
    for kind, x in blocks(open(f"{H}/{src}").read().split("\n")):
        if kind == "table": table(d, *x, size=size or 9); continue
        if x.startswith("# "): para(d, x[2:], bold=True, size=14); continue
        if x.startswith("## "): heading(d, x[3:], 2); continue
        if x.startswith("**Table"): para(d, x, keep=True); continue
        if x.startswith("![") and "](" in x:  # embedded figure (local file; dataset-derived images are never committed)
            f = x[x.index("](") + 2:x.rindex(")")]; f = f if f.startswith("/") else f"{H}/{f}"
            if os.path.exists(f): d.add_picture(f, width=Cm(15)); continue
        para(d, x).paragraph_format.space_after = Pt(6)
    d.save(f"{OUT}/{dst}")


if __name__ == "__main__":
    manuscript(); simple("supplement_filled.md", "Supplementary_material.docx"); simple("TRIPOD_AI_checklist.md", "TRIPOD_AI_checklist.docx", 1.0, 8)
    simple("cover_letter_filled.md", "Cover_letter.docx", 1.15); print("built", sorted(os.listdir(OUT)))
