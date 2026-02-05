# Presentation: Dietary Nutrient Intake and Sleep Duration Among U.S. Adults

## Overview
10-slide LaTeX Beamer presentation summarizing the study findings from NHANES 2013-2018.

## Files
- `presentation.tex` - LaTeX Beamer source
- `presentation.pdf` - Compiled PDF (10 slides)

## Slide Outline
1. **Title Slide** - Study title, author, institution
2. **Background** - Problem statement, biological pathways, literature gaps
3. **Study Design** - NHANES data, population, sleep categories, 15 nutrients
4. **Methods** - Analytical approach, models, FDR correction, covariates
5. **STROBE Flow** - Participant flow diagram (18,157 → 3,826)
6. **Key Results: Short Sleep** - Three FDR-significant nutrients + nominally significant trends
7. **Forest Plot** - Visual summary of all 15 nutrient associations
8. **Sex Stratification** - Female-driven micronutrient effects, male-driven caffeine effect
9. **Biological Mechanisms** - Caffeine/adenosine, B12/melatonin, Zinc/GABA pathways
10. **Conclusions** - Key findings, public health implications, future directions

## Compilation
```bash
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH"
pdflatex -interaction=nonstopmode presentation.tex
pdflatex -interaction=nonstopmode presentation.tex
```

## Dependencies
- LaTeX Beamer class (Madrid theme, whale color theme)
- Packages: graphicx, booktabs, adjustbox
- Figures: `../04-analysis/outputs/figures/strobe_flow_diagram.png`, `../04-analysis/outputs/figures/forest_short_sleep.png`
