# LaTeX Academic Manuscripts (`docs/report/latex/`)

This directory contains the standalone, publication-grade LaTeX manuscripts in both Vietnamese and English along with the shared IEEE-ordered BibTeX bibliography.

## Contents

- `manuscript_en.tex` — Complete English academic manuscript corresponding to `docs/report/manuscript_en.md`.
- `manuscript_vi.tex` — Complete Vietnamese academic manuscript corresponding to `docs/report/manuscript_v2.md` (compatible with both `pdflatex` via `T5`/`utf8`/`babel[vietnamese]` and `xelatex`/`lualatex` via `fontspec`/`babel[vietnamese]`).
- `references.bib` — Clean BibTeX bibliography containing all 29 verified entries (`[1]`--`[29]`), formatted for `\bibliographystyle{IEEEtran}` with internal audit notes removed.

## Image Paths

Both `.tex` files configure:
```latex
\graphicspath{{../../../figures/}{figures/}}
```
- **When compiling inside the repository (`docs/report/latex/`):** All 8 figures are automatically resolved from `../../../figures/`.
- **When uploading to Overleaf:** Upload the contents of `docs/report/latex/` together with the repository's `figures/` folder placed at `docs/report/latex/figures/` (preserving `figures/*.png` and `figures/paper_repro/full/*.png`), or upload the entire repository preserving directory structure.

## Local Compilation Commands

> **Note:** Set your working directory to `docs/report/latex/` before running commands below.

### Option A: `pdflatex` + `bibtex` (Standard TeX Live / MiKTeX)

Requires `vntex` / `babel-vietnamese` packages for `manuscript_vi.tex` (included in TeX Live full and MiKTeX auto-install).

```bash
# English manuscript
pdflatex -interaction=nonstopmode manuscript_en.tex
bibtex manuscript_en
pdflatex -interaction=nonstopmode manuscript_en.tex
pdflatex -interaction=nonstopmode manuscript_en.tex

# Vietnamese manuscript
pdflatex -interaction=nonstopmode manuscript_vi.tex
bibtex manuscript_vi
pdflatex -interaction=nonstopmode manuscript_vi.tex
pdflatex -interaction=nonstopmode manuscript_vi.tex
```

### Option B: `xelatex` + `bibtex` (Recommended for Unicode / Windows / macOS)

```bash
xelatex -interaction=nonstopmode manuscript_en.tex
bibtex manuscript_en
xelatex -interaction=nonstopmode manuscript_en.tex
xelatex -interaction=nonstopmode manuscript_en.tex

xelatex -interaction=nonstopmode manuscript_vi.tex
bibtex manuscript_vi
xelatex -interaction=nonstopmode manuscript_vi.tex
xelatex -interaction=nonstopmode manuscript_vi.tex
```

### Option C: `latexmk` (One-step build)

```bash
latexmk -pdf -bibtex manuscript_en.tex
latexmk -xelatex -bibtex manuscript_vi.tex
```

## Reference Ordering

Both manuscripts introduce all 29 citations in exact first-appearance order (`[1]`--`[29]`) matching `docs/report/manuscript_v2.md` and `docs/report/manuscript_en.md` under `\bibliographystyle{IEEEtran}`.
