"""T52: Xuat bao cao Markdown hoan chinh sang Microsoft Word (.docx) va PDF (.pdf)."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from fpdf import FPDF


# Anh xa cac ky hieu LaTeX thuong gap sang Unicode sach de hien thi dep trong Word/PDF
LATEX_MAP = [
    (r"\\mathcal\{([A-Za-z])\}", r"\1"),
    (r"\\mathbb\{R\}", "R"),
    (r"\\mathrm\{([^}]*)\}", r"\1"),
    (r"\\mathbf\{([^}]*)\}", r"\1"),
    (r"\\text\{([^}]*)\}", r"\1"),
    (r"\\operatorname\{([^}]*)\}", r"\1"),
    (r"\\hat\{R\}", "R̂"),
    (r"\\bar\{([^}]*)\}", r"\1̄"),
    (r"\\tilde\{([^}]*)\}", r"\1̃"),
    (r"\\lVert", "‖"),
    (r"\\rVert", "‖"),
    (r"\\left", ""),
    (r"\\right", ""),
    (r"\\big", ""),
    (r"\\Big", ""),
    (r"\\underbrace\{([^}]*)\}_\{([^}]*)\}", r"\1 [\2]"),
    (r"\\frac\{([^}]*)\}\{([^}]*)\}", r"(\1)/(\2)"),
    (r"\\tfrac\{([^}]*)\}\{([^}]*)\}", r"(\1)/(\2)"),
    (r"\\sum_\{([^}]*)\}\^\{([^}]*)\}", r"Σ_{\1}^{\2}"),
    (r"\\prod_\{([^}]*)\}\^\{([^}]*)\}", r"Π_{\1}^{\2}"),
    (r"\\sum_([A-Za-z0-9]+)", r"Σ_\1"),
    (r"\\prod_([A-Za-z0-9]+)", r"Π_\1"),
    (r"\\sum", "Σ"),
    (r"\\prod", "Π"),
    (r"\\int_0\^\{([^}]*)\}", r"∫_0^{\1}"),
    (r"\\min_\{([^}]*)\}", r"min_{\1}"),
    (r"\\max", "max"),
    (r"\\exp", "exp"),
    (r"\\ln", "ln"),
    (r"\\times", "×"),
    (r"\\cdot", "·"),
    (r"\\approx", "≈"),
    (r"\\pm", "±"),
    (r"\\le", "≤"),
    (r"\\ge", "≥"),
    (r"\\neq", "≠"),
    (r"\\infty", "∞"),
    (r"\\emptyset", "∅"),
    (r"\\chi", "χ"),
    (r"\\qquad", "   "),
    (r"\\text\{--\}", "–"),
    (r"\\in\b", "∈"),
    (r"\\subseteq", "⊆"),
    (r"\\to", "→"),
    (r"\\rightarrow", "→"),
    (r"\\implies", "⇒"),
    (r"\\forall", "∀"),
    (r"\\dots", "…"),
    (r"\\theta", "θ"),
    (r"\\sigma", "σ"),
    (r"\\rho", "ρ"),
    (r"\\phi", "φ"),
    (r"\\varepsilon", "ε"),
    (r"\\ell", "ℓ"),
    (r"\\tau", "τ"),
    (r"\\delta", "δ"),
    (r"\\Delta", "Δ"),
    (r"\\Omega", "Ω"),
    (r"\\Phi", "Φ"),
    (r"\\Gamma", "Γ"),
    (r"\\pi", "π"),
    (r"\\beta", "β"),
    (r"\\alpha", "α"),
    (r"\\gamma", "γ"),
    (r"\\;", " "),
    (r"\\,", " "),
    (r"\\!", ""),
]


def _clean_math_and_unicode(text: str, lang: str = "vi") -> str:
    """Chuyen LaTeX va link sang Unicode sach, giu nguyen **bold**/*italic*/`code` cho DOCX."""
    s = text.strip()

    def _rep_math(m):
        inner = m.group(1)
        inner = inner.replace(r"\{", "__LB__").replace(r"\}", "__RB__")
        inner = inner.replace(r"\_", "_")
        inner = re.sub(r"(\d)\{,\}(\d)", r"\1,\2", inner)
        for pat, repl in LATEX_MAP:
            inner = re.sub(pat, repl, inner)
        inner = inner.replace("--", "–")
        inner = inner.replace("{", "").replace("}", "")
        inner = inner.replace("__LB__", "{").replace("__RB__", "}")
        return inner

    s = re.sub(r"\$\$(.+?)\$\$", _rep_math, s)
    s = re.sub(r"\$(.+?)\$", _rep_math, s)
    s = s.replace(r"\_", "_")
    # Loai bo markdown links [text](url) -> text
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    in_word = "thuộc" if lang == "vi" else "in"
    forall_word = "với mọi" if lang == "vi" else "for all"
    for bad, good in [("‖", "||"), ("ℓ", "l"), ("∈", in_word), ("∀", forall_word), ("⇒", "=>"),
                      ("⊆", "subset="), ("∅", "Ø"), ("Π", "Prod"), ("Σ", "Sum"), ("∫", "Int"), ("R̂", "R_hat")]:
        s = s.replace(bad, good)
    return s


def strip_md_style(s: str) -> str:
    """Loai bo danh dau **bold**, *italic*, `code` de xuat plain text cho PDF/heading."""
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"\1", s)
    return s.replace("`", "")


def clean_inline(text: str, lang: str = "vi") -> str:
    """Chuyen markdown/LaTeX inline thanh van ban Unicode sach."""
    return strip_md_style(_clean_math_and_unicode(text, lang=lang))


def _format_caption(cap: str, lang: str = "vi") -> str:
    c = cap.strip()
    if c.lower().startswith(("hình ", "hinh ", "figure ", "fig. ")):
        return c
    return f"{'Hình' if lang == 'vi' else 'Figure'}: {c}"


def parse_markdown(md_text: str, lang: str = "vi"):
    """Phan tich Markdown thanh danh sach block co cau truc."""
    lines = md_text.splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        if stripped in ("---", "***"):
            blocks.append(("hr", ""))
            i += 1
            continue
        if stripped.startswith("```"):
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            blocks.append(("code", "\n".join(code_lines)))
            i += 1
            continue
        if stripped.startswith("$$"):
            if stripped.endswith("$$") and len(stripped) > 4:
                blocks.append(("math", clean_inline(stripped, lang)))
                i += 1
            else:
                mlines = [stripped]
                i += 1
                while i < len(lines):
                    mlines.append(lines[i].strip())
                    if lines[i].strip().endswith("$$"):
                        i += 1
                        break
                    i += 1
                blocks.append(("math", clean_inline(" ".join(mlines), lang)))
            continue
        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", stripped)
        if m_img:
            blocks.append(("image", (clean_inline(m_img.group(1), lang), m_img.group(2))))
            i += 1
            continue
        m_head = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m_head:
            blocks.append(("heading", (len(m_head.group(1)), clean_inline(m_head.group(2), lang))))
            i += 1
            continue
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[-:| ]+\|\s*$", lines[i + 1]):
            tlines = [stripped]
            i += 2  # bo dong separator
            while i < len(lines) and lines[i].strip().startswith("|"):
                tlines.append(lines[i].strip())
                i += 1
            rows = [[clean_inline(c, lang) for c in row.strip("|").split("|")] for row in tlines]
            blocks.append(("table", rows))
            continue
        if stripped.startswith(">"):
            qlines = [stripped.lstrip("> ").strip()]
            i += 1
            while i < len(lines) and lines[i].strip().startswith(">"):
                qlines.append(lines[i].strip().lstrip("> ").strip())
                i += 1
            blocks.append(("quote", _clean_math_and_unicode(" ".join(qlines), lang)))
            continue
        if re.match(r"^([-*]|\d+\.)\s+", stripped):
            items = [_clean_math_and_unicode(stripped, lang)]
            i += 1
            while i < len(lines) and re.match(r"^([-*]|\d+\.)\s+", lines[i].strip()):
                items.append(_clean_math_and_unicode(lines[i].strip(), lang))
                i += 1
            blocks.append(("list", items))
            continue
        # Doan van binh thuong
        plines = [stripped]
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if not nxt or nxt.startswith(("#", "```", "$$", ">", "|", "---", "![")) or re.match(r"^([-*]|\d+\.)\s+", nxt):
                break
            plines.append(nxt)
            i += 1
        blocks.append(("para", _clean_math_and_unicode(" ".join(plines), lang)))
    return blocks


def resolve_img(base_dir: Path, rel_path: str) -> Path | None:
    p = (base_dir / rel_path).resolve()
    if p.exists():
        return p
    alt = (Path.cwd() / rel_path.lstrip("./")).resolve()
    return alt if alt.exists() else None


def _add_styled_runs(p, rich_text: str, default_italic: bool = False):
    token_re = re.compile(r"(`[^`]+`|\*\*[^*]+?\*\*|\*[^*\s][^*]*?\*)")
    pos = 0
    for m in token_re.finditer(rich_text):
        if m.start() > pos:
            r = p.add_run(rich_text[pos:m.start()])
            r.italic = default_italic
        tok = m.group(0)
        if tok.startswith("**"):
            r = p.add_run(strip_md_style(tok[2:-2]))
            r.bold = True
            r.italic = default_italic
        elif tok.startswith("`"):
            r = p.add_run(tok[1:-1])
            r.font.name = "Consolas"
            r.font.size = Pt(9.5)
        else:
            r = p.add_run(tok[1:-1])
            r.italic = True
        pos = m.end()
    if pos < len(rich_text):
        r = p.add_run(rich_text[pos:])
        r.italic = default_italic


def export_docx(blocks, base_dir: Path, out_path: Path, lang: str = "vi"):
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Arial"
    style.font.size = Pt(10.5)

    for kind, val in blocks:
        if kind == "hr":
            continue
        if kind == "heading":
            lvl, txt = val
            h = doc.add_heading(txt, level=min(lvl, 4))
            for r in h.runs:
                r.font.name = "Arial"
        elif kind == "para":
            p = doc.add_paragraph()
            _add_styled_runs(p, val)
        elif kind == "math":
            p = doc.add_paragraph()
            p.alignment = 1
            r = p.add_run(val)
            r.italic = True
        elif kind == "quote":
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.35)
            _add_styled_runs(p, val, default_italic=True)
        elif kind == "list":
            for it in val:
                is_bullet = it.startswith(("- ", "* "))
                txt = it[2:] if is_bullet else it
                p = doc.add_paragraph(style="List Bullet" if is_bullet else None)
                _add_styled_runs(p, txt)
        elif kind == "code":
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.2)
            r = p.add_run(val)
            r.font.name = "Consolas"
            r.font.size = Pt(8.5)
        elif kind == "table":
            if not val:
                continue
            ncols = max(len(r) for r in val)
            tbl = doc.add_table(rows=len(val), cols=ncols)
            tbl.style = "Table Grid"
            for r_i, row in enumerate(val):
                for c_i in range(ncols):
                    cell_txt = row[c_i] if c_i < len(row) else ""
                    cell = tbl.cell(r_i, c_i)
                    cell.text = cell_txt
                    for par in cell.paragraphs:
                        for run in par.runs:
                            run.font.name = "Arial"
                            run.font.size = Pt(8.5)
                            if r_i == 0:
                                run.bold = True
            doc.add_paragraph("")
        elif kind == "image":
            cap, rel = val
            img_p = resolve_img(base_dir, rel)
            if img_p is not None:
                doc.add_picture(str(img_p), width=Inches(6.2))
                p = doc.add_paragraph(_format_caption(cap, lang))
                p.alignment = 1
                for r in p.runs:
                    r.italic = True
                    r.font.size = Pt(9)
                    r.font.color.rgb = RGBColor(80, 80, 80)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))


class ReportPDF(FPDF):
    def __init__(self, *args, lang: str = "vi", **kwargs):
        super().__init__(*args, **kwargs)
        self.lang = lang

    def footer(self):
        self.set_y(-12)
        self.set_font("ArialUni", "", 8)
        self.set_text_color(110, 110, 110)
        lbl = "Trang" if self.lang == "vi" else "Page"
        self.cell(0, 8, f"{lbl} {self.page_no()}", align="C")


def _pdf_safe(txt: str) -> str:
    # Giu Unicode tieng Viet day du cho Arial TrueType, chi thay cac ky tu dac biet ngoai bang ma
    return "".join(ch if ord(ch) < 0xFFFF else "?" for ch in txt)


def export_pdf(blocks, base_dir: Path, out_path: Path, lang: str = "vi"):
    pdf = ReportPDF(orientation="P", unit="mm", format="A4", lang=lang)
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_font("ArialUni", "", r"C:\Windows\Fonts\arial.ttf")
    pdf.add_font("ArialUni", "B", r"C:\Windows\Fonts\arialbd.ttf")
    pdf.add_font("ArialUni", "I", r"C:\Windows\Fonts\ariali.ttf")
    pdf.add_font("ConsolaUni", "", r"C:\Windows\Fonts\consola.ttf")
    pdf.add_page()
    usable_w = pdf.w - pdf.l_margin - pdf.r_margin

    for kind, val in blocks:
        pdf.set_text_color(20, 20, 20)
        if kind == "hr":
            pdf.ln(2)
            y = pdf.get_y()
            pdf.set_draw_color(200, 200, 200)
            pdf.line(pdf.l_margin, y, pdf.w - pdf.r_margin, y)
            pdf.ln(3)
        elif kind == "heading":
            lvl, txt = val
            sizes = {1: 15, 2: 12.5, 3: 11, 4: 10.5}
            pdf.ln(3 if lvl <= 2 else 2)
            pdf.set_font("ArialUni", "B", sizes.get(lvl, 10.5))
            pdf.multi_cell(usable_w, 6.2, _pdf_safe(txt))
            pdf.ln(1.5)
        elif kind == "para":
            pdf.set_font("ArialUni", "", 10)
            pdf.multi_cell(usable_w, 5.2, _pdf_safe(strip_md_style(val)))
            pdf.ln(2)
        elif kind == "math":
            pdf.set_font("ArialUni", "I", 9.8)
            pdf.multi_cell(usable_w, 5.2, _pdf_safe(val), align="C")
            pdf.ln(2)
        elif kind == "quote":
            pdf.set_font("ArialUni", "I", 9.5)
            pdf.set_x(pdf.l_margin + 6)
            pdf.multi_cell(usable_w - 6, 5.0, _pdf_safe(strip_md_style(val)))
            pdf.ln(2)
        elif kind == "list":
            pdf.set_font("ArialUni", "", 9.8)
            for it in val:
                pdf.set_x(pdf.l_margin + 4)
                pdf.multi_cell(usable_w - 4, 5.0, _pdf_safe(strip_md_style(it)))
            pdf.ln(2)
        elif kind == "code":
            pdf.set_font("ConsolaUni", "", 7.5)
            pdf.set_fill_color(245, 246, 248)
            pdf.multi_cell(usable_w, 4.0, _pdf_safe(val), fill=True)
            pdf.ln(2.5)
        elif kind == "table":
            if not val:
                continue
            ncols = max(len(r) for r in val)
            pdf.set_font("ArialUni", "", 7.8)
            with pdf.table(
                borders_layout="HORIZONTAL_LINES",
                cell_fill_color=(244, 246, 249),
                cell_fill_mode="ROWS",
                line_height=4.4,
                text_align="LEFT",
                width=usable_w,
            ) as table:
                for r_i, row_data in enumerate(val):
                    row = table.row()
                    if r_i == 0:
                        pdf.set_font("ArialUni", "B", 7.8)
                    else:
                        pdf.set_font("ArialUni", "", 7.6)
                    for c_i in range(ncols):
                        txt = row_data[c_i] if c_i < len(row_data) else ""
                        row.cell(_pdf_safe(txt))
            pdf.ln(3)
        elif kind == "image":
            cap, rel = val
            img_p = resolve_img(base_dir, rel)
            if img_p is not None:
                if pdf.get_y() > pdf.h - 85:
                    pdf.add_page()
                pdf.image(str(img_p), x=pdf.l_margin + 4, w=usable_w - 8)
                pdf.ln(1.5)
                pdf.set_font("ArialUni", "I", 8.5)
                pdf.set_text_color(80, 80, 80)
                pdf.multi_cell(usable_w, 4.5, _pdf_safe(_format_caption(cap, lang)), align="C")
                pdf.ln(3)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    pdf.output(str(out_path))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=["vi", "en"], default="vi")
    ap.add_argument("--src", default="docs/report/manuscript_v2.md")
    ap.add_argument("--docx", default="docs/report/Bao_cao_Dynamic_Multi_UAV_Routing.docx")
    ap.add_argument("--pdf", default="docs/report/Bao_cao_Dynamic_Multi_UAV_Routing.pdf")
    a = ap.parse_args()

    src_path = Path(a.src).resolve()
    md_text = src_path.read_text(encoding="utf-8")
    blocks = parse_markdown(md_text, lang=a.lang)
    export_docx(blocks, src_path.parent, Path(a.docx), lang=a.lang)
    export_pdf(blocks, src_path.parent, Path(a.pdf), lang=a.lang)
    print("Exported:", a.docx, "and", a.pdf)


if __name__ == "__main__":
    main()
