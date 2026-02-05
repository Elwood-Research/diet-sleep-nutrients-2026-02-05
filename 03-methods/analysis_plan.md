# Analysis Plan

## Dietary Nutrient Intake and Sleep Duration: NHANES 2013-2018

---

## Execution Overview

This document provides the step-by-step implementation plan for the analysis scripts. All scripts run inside the `nhanes-analysis-vault` Docker container with `/data:ro` for NHANES data and `/study` for study outputs.

---

## Phase 1: Data Preparation

### Step 1.1: Load and Append NHANES Cycles

```
Input files (mounted at /data):
  - DEMO_H.csv, DEMO_I.csv, DEMO_J.csv
  - DR1TOT_H.csv, DR1TOT_I.csv, DR1TOT_J.csv
  - SLQ_H.csv, SLQ_I.csv, SLQ_J.csv
  - BMX_H.csv, BMX_I.csv, BMX_J.csv

Action:
  1. Read each dataset for cycles H, I, J
  2. Add a cycle indicator column (H=2013-2014, I=2015-2016, J=2017-2018)
  3. Append across cycles within each dataset component
  4. Verify SEQN uniqueness across appended datasets
```

### Step 1.2: Merge Datasets

```
Merge strategy (all inner joins on SEQN):
  1. DEMO (demographics + survey design) as the base
  2. Merge DR1TOT (dietary intakes) onto DEMO
  3. Merge SLQ (sleep data) onto merged dataset
  4. Merge BMX (body measures) onto merged dataset

Result: Single analytic DataFrame with all required variables
```

### Step 1.3: Apply Inclusion/Exclusion Criteria (STROBE Flow)

```
Sequential exclusion steps (track N removed at each step):
  1. Start: Total merged sample (N = ~29,400)
  2. Exclude: Age < 20 years
  3. Exclude: RIDSTATR != 2 (not both interviewed and MEC examined)
  4. Exclude: DR1DRSTZ != 1 (unreliable/incomplete dietary recall)
  5. Exclude: SLD010H missing, or SLD010H in [77, 99] (refused/don't know)
  6. Exclude: SLD010H == 12 (top-coded value, 12+ hours)
  7. Exclude: RIDEXPRG == 1 (pregnant women)
  8. Exclude: Implausible energy intake
     - Females: DR1TKCAL < 500 or DR1TKCAL > 5000
     - Males: DR1TKCAL < 500 or DR1TKCAL > 8000
  9. Exclude: WTMEC2YR <= 0 or missing
  10. Exclude: Outliers with |z| > 4 on any continuous variable (iterative)
  11. Exclude: Missing covariates (listwise deletion)
  12. Record final analytic N

Output: STROBE flow diagram data (JSON/CSV with counts at each step)
```

### Step 1.4: Construct Analysis Variables

```
Derived variables:
  1. Adjusted weight: WTMEC6YR = WTMEC2YR / 3
  2. Sleep categories:
     - Short: SLD010H < 7
     - Recommended: 7 <= SLD010H <= 9
     - Long: SLD010H > 9
  3. Nutrient densities (per 1000 kcal) for 13 nutrients:
     - PROT_density = DR1TPROT / DR1TKCAL * 1000
     - CARB_density = DR1TCARB / DR1TKCAL * 1000
     - SUGR_density = DR1TSUGR / DR1TKCAL * 1000
     - FIBE_density = DR1TFIBE / DR1TKCAL * 1000
     - TFAT_density = DR1TTFAT / DR1TKCAL * 1000
     - SFAT_density = DR1TSFAT / DR1TKCAL * 1000
     - VD_density   = DR1TVD   / DR1TKCAL * 1000
     - MAGN_density = DR1TMAGN / DR1TKCAL * 1000
     - VB6_density  = DR1TVB6  / DR1TKCAL * 1000
     - VB12_density = DR1TVB12 / DR1TKCAL * 1000
     - IRON_density = DR1TIRON / DR1TKCAL * 1000
     - CALC_density = DR1TCALC / DR1TKCAL * 1000
     - ZINC_density = DR1TZINC / DR1TKCAL * 1000
  4. Caffeine: absolute intake (DR1TCAFF in mg), no density standardization
  5. Total energy: absolute intake (DR1TKCAL in kcal), used as covariate
  6. Z-score-standardized nutrients: each density variable standardized to mean=0, SD=1
     using survey-weighted mean and SD (for per-SD OR interpretation)
```

---

## Phase 2: Descriptive Analysis

### Step 2.1: Table 1 — Weighted Descriptive Statistics by Sleep Category

```
For each sleep category (Short, Recommended, Long) and overall:

Continuous variables (weighted mean, SE):
  - Age, BMI, Income-to-poverty ratio
  - Total energy intake (kcal)
  - All 15 nutrient intakes (absolute)
  - All 14 nutrient densities (per 1000 kcal)

Categorical variables (weighted %, 95% CI):
  - Sex
  - Race/ethnicity (RIDRETH3)
  - Education (DMDEDUC2)
  - Sleep category distribution

Group comparison tests:
  - Continuous: survey-weighted ANOVA (Wald F-test)
  - Categorical: Rao-Scott chi-square test

Output: LaTeX table -> /study/04-analysis/outputs/tables/table1_descriptive.tex
```

### Step 2.2: Correlation Matrix

```
Compute pairwise Pearson correlations among all nutrient density variables
(survey-weighted).

Output:
  - Heatmap figure -> /study/04-analysis/outputs/figures/nutrient_correlation_heatmap.png
  - Correlation coefficient table for flagging |r| > 0.70 pairs
```

---

## Phase 3: Primary Regression Analysis

### Step 3.1: Multinomial Logistic Regression — Individual Nutrients

```
For each of 15 nutrients (14 density + caffeine absolute):
  For each of 3 models (unadjusted, demographic-adjusted, fully adjusted):
    Fit survey-weighted multinomial logistic regression:
      Outcome: sleep_category (Short vs Recommended, Long vs Recommended)
      Exposure: z-scored nutrient (for per-SD OR interpretation)
      
      Model 1 covariates: none (exposure only)
      Model 2 covariates: age, sex, race/ethnicity, education, income-to-poverty, total energy
      Model 3 covariates: Model 2 + BMI
      
    Extract: OR, 95% CI, p-value for each comparison (Short, Long)

Total models: 15 nutrients x 3 tiers = 45 model fits
Total OR estimates: 45 x 2 comparisons = 90

Apply Benjamini-Hochberg FDR correction within each model tier x comparison.

Output:
  - Results table -> /study/04-analysis/outputs/tables/table2_short_sleep_regression.tex
  - Results table -> /study/04-analysis/outputs/tables/table3_long_sleep_regression.tex
  - Forest plot (Short) -> /study/04-analysis/outputs/figures/forest_short_sleep.png
  - Forest plot (Long) -> /study/04-analysis/outputs/figures/forest_long_sleep.png
```

### Step 3.2: VIF Diagnostics

```
For Model 3, compute VIF for all covariates + nutrient.
Flag if VIF > 5 for any variable.

Output: Supplementary table -> /study/04-analysis/outputs/tables/tableS4_vif.tex
```

---

## Phase 4: Subgroup Analyses

### Step 4.1: Stratified by Sex

```
For each nutrient, fit Model 3 separately for:
  - Males (RIAGENDR == 1)
  - Females (RIAGENDR == 2)
Using domain analysis (full design, domain indicator).

Test sex x nutrient interaction in pooled model (alpha = 0.10).

Output:
  - Table 4 -> /study/04-analysis/outputs/tables/table4_sex_subgroup.tex
```

### Step 4.2: Stratified by Race/Ethnicity

```
For each nutrient, fit Model 3 separately for:
  - Non-Hispanic White (RIDRETH3 == 3)
  - Non-Hispanic Black (RIDRETH3 == 4)
  - Hispanic (RIDRETH3 in [1, 2])
  - Non-Hispanic Asian (RIDRETH3 == 6)
Using domain analysis.

Test race x nutrient interaction in pooled model (alpha = 0.10).

Output:
  - Table 5 -> /study/04-analysis/outputs/tables/table5_race_subgroup.tex
```

---

## Phase 5: Sensitivity Analyses

### Step 5.1: Binary Sleep Outcome

```
Recode sleep: Short (< 7h) = 1, Adequate (>= 7h) = 0
Fit survey-weighted binary logistic regression for each nutrient (Model 3 only).

Output: Supplementary table S3 -> /study/04-analysis/outputs/tables/tableS3_sensitivity.tex
```

### Step 5.2: Alternative Cutpoints

```
Recode sleep: Short (< 6h), Recommended (6-8h), Long (> 8h)
Fit multinomial logistic regression for each nutrient (Model 3 only).

Output: Appended to Supplementary table S3
```

### Step 5.3: Continuous Sleep Duration

```
Fit survey-weighted linear regression:
  Outcome: SLD010H (continuous hours)
  For each nutrient (Model 3 covariates)
Report: beta coefficient, 95% CI, p-value per SD increase in nutrient

Output: Appended to Supplementary table S3
```

### Step 5.4: Alternative Weights (WTDRD1/3)

```
Repeat Model 3 using WTDRD1/3 instead of WTMEC2YR/3.
Compare ORs with primary analysis.

Output: Supplementary table S5 -> /study/04-analysis/outputs/tables/tableS5_dietary_weights.tex
```

### Step 5.5: Exclude Diagnosed Sleep Disorders

```
Exclude participants with SLQ060 == 1.
Repeat Model 3 for each nutrient.
Compare ORs with primary analysis.

Output: Appended to Supplementary table S3
```

### Step 5.6: Nutrient Quartile Models

```
For each nutrient density, compute survey-weighted quartile boundaries.
Create quartile indicator variables (Q1 = reference).
Fit Model 3 with quartile indicators.
Test for trend using quartile median as continuous variable.

Output: Summary table (in supplementary materials)
```

---

## Phase 6: STROBE Flow Diagram Generation

```
Using exclusion counts from Step 1.3:
  Generate a flow diagram (matplotlib/graphviz) showing:
    - Starting N (all 3 cycles)
    - Each exclusion step with N removed and reason
    - Final analytic N
    - Weighted population estimate

Output: /study/04-analysis/outputs/figures/strobe_flow_diagram.png
```

---

## Phase 7: Results Summary

```
Compile all key findings into a structured summary:
  - Sample characteristics
  - Top significant nutrient associations (FDR q < 0.05)
  - Effect modification findings
  - Sensitivity analysis concordance

Output: /study/04-analysis/results_summary.md
```

---

## Output File Manifest

| File | Location |
|---|---|
| Analysis script | /study/04-analysis/scripts/analysis.py |
| STROBE flow diagram | /study/04-analysis/outputs/figures/strobe_flow_diagram.png |
| Correlation heatmap | /study/04-analysis/outputs/figures/nutrient_correlation_heatmap.png |
| Forest plot (short sleep) | /study/04-analysis/outputs/figures/forest_short_sleep.png |
| Forest plot (long sleep) | /study/04-analysis/outputs/figures/forest_long_sleep.png |
| Dose-response curves | /study/04-analysis/outputs/figures/dose_response_curves.png |
| Table 1 (descriptive) | /study/04-analysis/outputs/tables/table1_descriptive.tex |
| Table 2 (short sleep regression) | /study/04-analysis/outputs/tables/table2_short_sleep_regression.tex |
| Table 3 (long sleep regression) | /study/04-analysis/outputs/tables/table3_long_sleep_regression.tex |
| Table 4 (sex subgroup) | /study/04-analysis/outputs/tables/table4_sex_subgroup.tex |
| Table 5 (race subgroup) | /study/04-analysis/outputs/tables/table5_race_subgroup.tex |
| Table S1 (missing data) | /study/04-analysis/outputs/tables/tableS1_missing_data.tex |
| Table S2 (outlier counts) | /study/04-analysis/outputs/tables/tableS2_outlier_counts.tex |
| Table S3 (sensitivity analyses) | /study/04-analysis/outputs/tables/tableS3_sensitivity.tex |
| Table S4 (VIF diagnostics) | /study/04-analysis/outputs/tables/tableS4_vif.tex |
| Table S5 (dietary weights) | /study/04-analysis/outputs/tables/tableS5_dietary_weights.tex |
| Results summary | /study/04-analysis/results_summary.md |
