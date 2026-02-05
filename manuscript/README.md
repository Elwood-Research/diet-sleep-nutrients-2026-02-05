# Manuscript: Dietary Nutrient Intake and Sleep Duration Among U.S. Adults

## Citation
Elwood Research. "Dietary Nutrient Intake and Sleep Duration Among U.S. Adults: A Cross-Sectional Analysis of NHANES 2013-2018." February 2026.

## Files
- `manuscript.tex` - LaTeX source
- `manuscript.pdf` - Compiled PDF (32 pages, double-spaced)

## Compilation
```bash
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH"
pdflatex -interaction=nonstopmode manuscript.tex
bibtex manuscript
pdflatex -interaction=nonstopmode manuscript.tex
pdflatex -interaction=nonstopmode manuscript.tex
```

## Dependencies
- TinyTeX or TeX Live 2025+
- Packages: geometry, setspace, lmodern, microtype, graphicx, adjustbox, booktabs, tabularx, float, caption, subcaption, longtable, amsmath, amssymb, enumitem, xcolor, authblk, natbib, hyperref
- Figures: `../04-analysis/outputs/figures/*.png`
- Tables: `../04-analysis/outputs/tables/*.tex`
- Bibliography: `../01-literature/references.bib`

## Structure
1. Title Page
2. Abstract (292 words)
3. Introduction (2 pages)
4. Methods (2.5 pages)
5. Results (3 pages + 4 tables + 5 figures)
6. Discussion (5 pages)
7. Conclusion (1 page)
8. References (30 citations)
