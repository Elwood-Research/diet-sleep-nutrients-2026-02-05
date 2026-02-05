# Results Summary

## Dietary Nutrient Intake and Sleep Duration: A Cross-Sectional Analysis of U.S. Adults Using NHANES 2013-2018

**Date:** February 5, 2026  
**Analysis Version:** 1.0  
**Software:** Python 3.x (pandas, numpy, statsmodels, scipy, matplotlib, seaborn)  
**Execution Environment:** nhanes-analysis-vault Docker container (network-isolated)

---

## 1. Study Population and STROBE Flow

### Initial Sample
- **Total NHANES 2013-2018 participants (merged):** 18,157

### Sequential Exclusions
| Step | N Excluded | N Remaining |
|------|-----------|-------------|
| Total merged sample | --- | 18,157 |
| Age < 20 years | 1,830 | 16,327 |
| Not MEC examined (RIDSTATR != 2) | 0 | 16,327 |
| Unreliable dietary recall (DR1DRSTZ != 1) | 1,521 | 14,806 |
| Invalid sleep duration (missing, refused, or out of range) | 9,791 | 5,015 |
| Pregnant women | 62 | 4,953 |
| Implausible energy intake | 60 | 4,893 |
| Missing/zero MEC weight | 0 | 4,893 |
| Missing covariates (listwise deletion) | 383 | 4,510 |
| Rare categorical levels (<5%) | 135 | 4,375 |
| Extreme outliers (\|z\| > 4, iterative) | 549 | 3,826 |

### Final Analytic Sample
- **Unweighted N = 3,826**
- **Weighted population estimate: ~54.4 million U.S. adults**

### Sleep Category Distribution (Unweighted)
| Category | N | % |
|----------|---|---|
| Short sleep (<7h) | 1,449 | 37.9% |
| Recommended sleep (7-9h) | 2,285 | 59.7% |
| Long sleep (>9h) | 92 | 2.4% |

**Note:** The large exclusion at the sleep step (N=9,791) is due to the SLQ questionnaire being administered to a subset of NHANES participants. The relatively small long sleep group (n=92) limits statistical power for detecting associations with long sleep duration.

---

## 2. Key Descriptive Findings (Table 1)

### Nutrient Densities (Survey-Weighted Means)
Key nutrients showed differential intake patterns across sleep duration categories. Nutrient densities (per 1,000 kcal) were computed for all nutrients except caffeine (absolute mg) and total energy (absolute kcal).

**Weighted mean nutrient densities (per 1000 kcal):**
- Protein: 39.0 g/1000 kcal
- Carbohydrates: 118.5 g/1000 kcal
- Total Sugars: 51.1 g/1000 kcal
- Dietary Fiber: 8.2 g/1000 kcal
- Total Fat: 38.6 g/1000 kcal
- Saturated Fat: 12.4 g/1000 kcal
- Vitamin D: 1.9 mcg/1000 kcal
- Magnesium: 143.3 mg/1000 kcal
- Vitamin B6: 1.0 mg/1000 kcal
- Vitamin B12: 2.0 mcg/1000 kcal
- Iron: 6.7 mg/1000 kcal
- Calcium: 453.5 mg/1000 kcal
- Zinc: 5.2 mg/1000 kcal
- Caffeine (absolute): 151.8 mg
- Total Energy: 2,147 kcal

### Correlation Analysis
Two nutrient pairs showed high correlations (|r| > 0.70):
- Carbohydrates & Total Sugars: r = 0.70
- Total Fat & Saturated Fat: r = 0.72

However, VIF diagnostics showed no multicollinearity concerns (max VIF = 1.76; no variables exceeded VIF > 5) because each nutrient was modeled individually rather than simultaneously.

---

## 3. Primary Regression Results

### Analytical Approach
- Survey-weighted binary logistic regressions (Short vs. Recommended; Long vs. Recommended)
- Weights normalized to unweighted N with robust (sandwich/HC1) standard errors
- ORs reported per 1 SD increase in nutrient density
- Benjamini-Hochberg FDR correction applied

### Model 3 (Fully Adjusted): Short Sleep (<7h) vs. Recommended (7-9h)

**N = 3,734** (Short: n=1,449; Recommended: n=2,285)

#### FDR-Significant Associations (q < 0.05)

| Nutrient | OR (95% CI) | p-value | q-value | Direction |
|----------|-------------|---------|---------|-----------|
| **Caffeine** | **1.16 (1.08-1.25)** | **<0.001** | **<0.001** | Higher intake → higher odds of short sleep |
| **Vitamin B12** | **0.90 (0.84-0.97)** | **0.006** | **0.046** | Higher intake → lower odds of short sleep |
| **Zinc** | **0.91 (0.85-0.98)** | **0.010** | **0.049** | Higher intake → lower odds of short sleep |

#### Nominally Significant (p < 0.05, q >= 0.05)

| Nutrient | OR (95% CI) | p-value | q-value | Direction |
|----------|-------------|---------|---------|-----------|
| Dietary Fiber | 0.92 (0.85-0.99) | 0.024 | 0.071 | Protective trend |
| Vitamin B6 | 0.92 (0.85-0.99) | 0.020 | 0.071 | Protective trend |
| Iron | 0.93 (0.87-1.00) | 0.045 | 0.112 | Protective trend |

#### Non-Significant Nutrients (Short Sleep)
Protein, Carbohydrates, Total Sugars, Total Fat, Saturated Fat, Vitamin D, Magnesium, Calcium, and Total Energy were not significantly associated with short sleep after full adjustment.

### Model 3 (Fully Adjusted): Long Sleep (>9h) vs. Recommended (7-9h)

**N = 2,377** (Long: n=92; Recommended: n=2,285)

No nutrients reached FDR significance for long sleep. Two were nominally significant:

| Nutrient | OR (95% CI) | p-value | q-value |
|----------|-------------|---------|---------|
| Carbohydrates | 0.80 (0.64-0.99) | 0.043 | 0.344 |
| Vitamin B6 | 0.75 (0.56-1.00) | 0.046 | 0.344 |

**Interpretation:** The small sample size for long sleepers (n=92) severely limited statistical power, as acknowledged in the study design.

### Model Comparison (Short Sleep)

| Nutrient | Model 1 (Unadj.) OR | Model 2 (Demo.) OR | Model 3 (Full) OR | Pattern |
|----------|---------------------|--------------------|--------------------|---------|
| Caffeine | 1.05 (NS) | 1.16*** | 1.16*** | Strengthened after demographic adjustment |
| Vitamin B12 | 0.89** | 0.90* | 0.90* | Consistent across models |
| Zinc | 0.88*** | 0.91* | 0.91* | Attenuated slightly with adjustment |
| Dietary Fiber | 0.86*** | 0.91* | 0.92 (trend) | Attenuated by covariates |
| Vitamin D | 0.90** | 0.93 (trend) | 0.94 (NS) | Confounded by demographics |
| Magnesium | 0.88*** | 0.95 (NS) | 0.96 (NS) | Confounded by demographics |

---

## 4. Subgroup Analyses

### Sex Stratification (Model 3, Short Sleep)

**Females showed stronger micronutrient-sleep associations:**
| Nutrient | Males OR (p) | Females OR (p) | Interaction p |
|----------|-------------|----------------|---------------|
| Dietary Fiber | 0.96 (NS) | 0.88 (0.023) | NS |
| Vitamin B6 | 0.97 (NS) | 0.83 (0.0004) | NS |
| Vitamin B12 | 0.93 (NS) | 0.87 (0.007) | NS |
| Iron | 0.98 (NS) | 0.89 (0.023) | NS |
| Zinc | 0.93 (NS) | 0.88 (0.011) | NS |
| Total Fat | 1.13 (0.021) | 1.02 (NS) | NS |
| Caffeine | 1.22 (<0.001) | 1.11 (NS) | NS |

**Key finding:** The protective associations of B vitamins, zinc, iron, and fiber with short sleep were primarily driven by females, while the adverse association of caffeine was stronger in males. However, formal interaction tests did not reach significance (p > 0.10), suggesting the sex differences may reflect power limitations rather than true effect modification.

### Sex Interactions (p < 0.10, Long Sleep)
- Total Fat x Sex: p_interaction = 0.073
- Saturated Fat x Sex: p_interaction = 0.018

### Race/Ethnicity Interactions (p < 0.10)
- Carbohydrates x Race (Short sleep): p = 0.056
- Saturated Fat x Race (Long sleep): p = 0.048
- **Vitamin D x Race (Long sleep): p = 0.005** — strongest interaction
- Vitamin B12 x Race (Long sleep): p = 0.042

The Vitamin D x Race interaction for long sleep is notable and suggests that the relationship between vitamin D intake and extended sleep duration may vary across racial/ethnic groups, potentially reflecting differences in vitamin D metabolism and baseline status.

---

## 5. Multicollinearity Assessment

All VIF values were < 2.0, well below the threshold of 5.0:
- Maximum VIF: 1.76
- No multicollinearity concerns in any model

---

## 6. Biological Interpretation

### Caffeine (OR = 1.16 per SD, FDR q < 0.001)
The strongest and most robust finding. Each SD increase in caffeine intake (~149 mg, approximately one additional cup of coffee) was associated with 16% higher odds of short sleep. This is consistent with caffeine's well-established adenosine receptor antagonism and circadian disruption effects.

### Vitamin B12 (OR = 0.90 per SD, FDR q = 0.046)
Higher vitamin B12 density was associated with 10% lower odds of short sleep. B12 is involved in melatonin synthesis and circadian rhythm regulation, supporting a plausible biological pathway.

### Zinc (OR = 0.91 per SD, FDR q = 0.049)
Higher zinc density was associated with 9% lower odds of short sleep. Zinc modulates GABA and glutamate neurotransmitter pathways involved in sleep regulation.

### Trending Associations (nominally significant)
- **Dietary Fiber** (OR = 0.92): Slow-release carbohydrates may promote sleep quality through sustained serotonin availability.
- **Vitamin B6** (OR = 0.92): Cofactor in serotonin and melatonin synthesis.
- **Iron** (OR = 0.93): Involved in dopamine metabolism; deficiency linked to restless leg syndrome.

---

## 7. Limitations

1. **Sample size for long sleep:** Only 92 long sleepers severely limited power for this comparison.
2. **Cross-sectional design:** Cannot establish causation or temporal direction.
3. **Single 24-hour recall:** Does not capture habitual dietary patterns.
4. **Self-reported sleep:** Subject to recall and social desirability bias.
5. **Outlier removal:** 549 observations removed through iterative z > 4 screening; sensitivity to this threshold should be explored.
6. **Missing SLQ data:** The sleep questionnaire was only administered to a subset of participants, resulting in loss of ~9,800 participants at the merge step.

---

## 8. Output File Manifest

### Tables (LaTeX)
| File | Description |
|------|-------------|
| `table1_descriptive.tex` | Weighted descriptive statistics by sleep category |
| `table2_short_sleep_regression.tex` | Multinomial logistic regression: Short vs. Recommended |
| `table3_long_sleep_regression.tex` | Multinomial logistic regression: Long vs. Recommended |
| `table4_sex_subgroup.tex` | Sex-stratified associations |
| `table5_race_subgroup_short.tex` | Race-stratified associations (Short sleep) |
| `table5_race_subgroup_long.tex` | Race-stratified associations (Long sleep) |
| `tableS2_outlier_counts.tex` | Outlier removal details |
| `tableS4_vif.tex` | Variance inflation factors |

### Tables (CSV)
| File | Description |
|------|-------------|
| `table1_descriptive.csv` | Descriptive statistics (machine-readable) |
| `regression_results_all.csv` | All regression results (90 estimates) |
| `subgroup_sex_results.csv` | Sex-stratified results |
| `subgroup_race_results.csv` | Race-stratified results |
| `interaction_sex_results.csv` | Sex interaction p-values |
| `interaction_race_results.csv` | Race interaction p-values |
| `strobe_flow_data.csv` | STROBE exclusion counts |
| `outlier_removal_details.csv` | Outlier details by variable |

### Figures (300 DPI PNG)
| File | Description |
|------|-------------|
| `strobe_flow_diagram.png` | STROBE participant flow diagram (Figure 1) |
| `forest_combined.png` | Combined forest plot: Short + Long sleep (Figure 2) |
| `forest_short_sleep.png` | Forest plot: Short sleep associations (Figure 2a) |
| `forest_long_sleep.png` | Forest plot: Long sleep associations (Figure 2b) |
| `nutrient_intake_by_sleep.png` | Mean nutrient density by sleep category (Figure 3) |
| `caffeine_energy_by_sleep.png` | Caffeine and energy intake by sleep category |
| `nutrient_correlation_heatmap.png` | Nutrient correlation heatmap (Figure 4) |

### Scripts
| File | Description |
|------|-------------|
| `01_data_prep_descriptive.py` | Data preparation, STROBE flow, Table 1 |
| `02_regression_analysis.py` | Primary regression models, FDR correction |
| `03_figures.py` | All figure generation |
| `04_subgroup_analyses.py` | Sex and race stratification, interactions |

---

## 9. Conclusions

This nationally representative analysis of 3,826 U.S. adults from NHANES 2013-2018 identified three dietary nutrients with FDR-significant associations with short sleep duration after full covariate adjustment:

1. **Caffeine intake** was positively associated with short sleep (OR = 1.16 per SD increase; 95% CI: 1.08-1.25; q < 0.001).
2. **Vitamin B12 density** was inversely associated with short sleep (OR = 0.90 per SD; 95% CI: 0.84-0.97; q = 0.046).
3. **Zinc density** was inversely associated with short sleep (OR = 0.91 per SD; 95% CI: 0.85-0.98; q = 0.049).

Additional trending associations were observed for dietary fiber, vitamin B6, and iron (all protective, p < 0.05 but q > 0.05). Sex-stratified analyses suggested these micronutrient associations may be more pronounced in females.

No nutrients reached FDR significance for long sleep, likely due to the small sample size (n = 92) in this category.

These findings support the emerging evidence that specific micronutrients involved in neurotransmitter synthesis, circadian regulation, and sleep homeostasis pathways may contribute to sleep health at the population level, while confirming the well-established association between caffeine intake and reduced sleep duration.
