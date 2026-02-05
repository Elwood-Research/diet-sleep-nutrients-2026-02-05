# Dietary Nutrient Intake and Sleep Duration Among U.S. Adults: A Cross-Sectional Analysis of NHANES 2013–2018

**Author:** Elwood Research  
**Email:** elwoodresearch@gmail.com  
**Date:** February 2026

---

## Abstract

**Background:** Emerging evidence suggests that specific dietary nutrients influence sleep duration through neurochemical pathways governing sleep-wake homeostasis, circadian rhythmicity, and neurotransmitter synthesis. However, few studies have simultaneously examined a comprehensive panel of macro- and micronutrients in relation to sleep duration using nationally representative data with rigorous multiple-testing correction.

**Methods:** We conducted a cross-sectional analysis of 3,826 adults aged 20 years and older from the National Health and Nutrition Examination Survey (NHANES) 2013–2018. Sleep duration was categorized as short (<7 hours/night), recommended (7–9 hours), or long (>9 hours). Fifteen dietary nutrients from Day 1 24-hour recalls were examined as exposures, standardized as nutrient densities per 1,000 kilocalories. Survey-weighted logistic regression models estimated odds ratios (ORs) per one-standard-deviation increase in each nutrient, adjusting for age, sex, race/ethnicity, education, income-to-poverty ratio, total energy intake, and body mass index. Benjamini–Hochberg false discovery rate (FDR) correction was applied to control for multiple comparisons. Subgroup analyses examined effect modification by sex.

**Results:** The sample represented approximately 54.4 million U.S. adults (37.9% short sleep, 59.7% recommended, 2.4% long sleep). Three nutrients survived FDR correction for short sleep: caffeine intake was positively associated (OR = 1.16; 95% CI: 1.08–1.25; q < 0.001), while vitamin B12 density (OR = 0.90; 95% CI: 0.84–0.97; q = 0.046) and zinc density (OR = 0.91; 95% CI: 0.85–0.98; q = 0.049) were inversely associated. Dietary fiber, vitamin B6, and iron showed nominally significant protective trends (p < 0.05, q > 0.05). Sex-stratified analyses revealed that micronutrient-protective effects were 2–3 times stronger in females, while the caffeine–short sleep association was more pronounced in males. No nutrients reached FDR significance for long sleep (n = 92).

**Conclusions:** Caffeine intake, vitamin B12 density, and zinc density are independently and robustly associated with short sleep duration among U.S. adults. These findings implicate adenosine antagonism, melatonin biosynthesis, and GABAergic neurotransmission as dietary-modifiable pathways influencing population-level sleep health, with notable sex-specific differences that have implications for targeted nutritional interventions.

**Keywords:** sleep duration; dietary nutrients; NHANES; caffeine; vitamin B12; zinc; cross-sectional study; nutritional epidemiology

---

## Key Findings

1. **Caffeine intake** is robustly associated with 16% higher odds of short sleep per standard-deviation increase (OR = 1.16, q < 0.001), consistent with adenosine receptor antagonism and melatonin suppression.
2. **Vitamin B12 density** is associated with 10% lower odds of short sleep (OR = 0.90, q = 0.046), implicating the melatonin biosynthesis pathway via S-adenosylmethionine-dependent methylation.
3. **Zinc density** is associated with 9% lower odds of short sleep (OR = 0.91, q = 0.049), consistent with zinc's role as a positive allosteric modulator of GABA-A receptors.
4. **Sex-specific effects:** Micronutrient-protective associations were 2–3 times stronger in females; the caffeine–short sleep association was more pronounced in males.
5. **Trending nutrients:** Dietary fiber, vitamin B6, and iron showed nominally significant protective trends that did not survive FDR correction.

---

## Directory Structure

```
diet-sleep-nutrients-2026-02-05/
├── README.md                          # This file
├── PROJECT.md                         # Research question and objectives
├── REQUIREMENTS.md                    # Study requirements
├── ROADMAP.md                         # Study roadmap
├── STATE.md                           # Study state tracking
├── 01-literature/                     # Literature review
│   ├── references.bib                 # BibTeX references (20+ verified citations)
│   ├── synthesis.md                   # Literature synthesis
│   └── reference_notes.md             # Reference notes
├── 02-research-plan/                  # Research design
│   ├── research_plan.md               # Study design and methods
│   └── hypotheses.md                  # Study hypotheses
├── 03-methods/                        # Methodology
│   ├── methods.md                     # Detailed methods
│   ├── variables.md                   # Variable definitions
│   └── analysis_plan.md              # Statistical analysis plan
├── 04-analysis/                       # Analysis
│   ├── results_summary.md             # Results narrative
│   ├── scripts/                       # Python analysis scripts
│   │   ├── 01_data_prep_descriptive.py
│   │   ├── 02_regression_analysis.py
│   │   ├── 03_figures.py
│   │   └── 04_subgroup_analyses.py
│   └── outputs/                       # Analysis outputs
│       ├── figures/                   # Publication-quality figures
│       │   ├── strobe_flow_diagram.png
│       │   ├── nutrient_intake_by_sleep.png
│       │   ├── forest_short_sleep.png
│       │   ├── forest_long_sleep.png
│       │   ├── forest_combined.png
│       │   ├── caffeine_energy_by_sleep.png
│       │   └── nutrient_correlation_heatmap.png
│       └── tables/                    # LaTeX and CSV tables
│           ├── table1_descriptive.tex
│           ├── table2_short_sleep_regression.tex
│           ├── table3_long_sleep_regression.tex
│           ├── table4_sex_subgroup.tex
│           ├── table5_race_subgroup_short.tex
│           ├── table5_race_subgroup_long.tex
│           └── ...
├── 05-conclusion/                     # Discussion and conclusions
│   └── discussion.md
├── manuscript/                        # LaTeX manuscript
│   ├── manuscript.tex                 # Source LaTeX
│   └── manuscript.pdf                 # Rendered PDF
└── presentation/                      # Beamer presentation
    ├── presentation.tex               # Source LaTeX
    └── presentation.pdf               # Rendered PDF
```

---

## Reproduction

Analysis scripts were executed inside an air-gapped Docker container to ensure data privacy:

```bash
# Build the analysis vault (one-time)
docker build -t nhanes-analysis-vault -f Dockerfile.analysis .

# Run analysis (network-isolated, read-only data mount)
docker run --rm \
  --network none \
  -v "/path/to/NHANES/Processed Data/Data:/data:ro" \
  -v "/path/to/this/study:/study" \
  nhanes-analysis-vault \
  python3 /study/04-analysis/scripts/01_data_prep_descriptive.py

# Repeat for scripts 02, 03, 04
```

**Note:** Raw NHANES participant-level data files are not included in this repository. To reproduce the analysis, download the required NHANES datasets (2013–2018 cycles: DEMO, SLQ, DR1TOT, BMX) from [CDC NHANES](https://wwwn.cdc.gov/nchs/nhanes/).

---

## Data Sources

- **NHANES 2013–2014 (Cycle H):** DEMO_H, SLQ_H, DR1TOT_H, BMX_H
- **NHANES 2015–2016 (Cycle I):** DEMO_I, SLQ_I, DR1TOT_I, BMX_I
- **NHANES 2017–2018 (Cycle J):** DEMO_J, SLQ_J, DR1TOT_J, BMX_J

---

## License

This research is provided for academic and educational purposes. NHANES data are publicly available from the National Center for Health Statistics (NCHS), Centers for Disease Control and Prevention (CDC).
