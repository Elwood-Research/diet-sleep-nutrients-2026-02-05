# Variable Specification: Dietary Nutrient Intake and Sleep Duration

**Study:** diet-sleep-nutrients-2026-02-05  
**Date:** 2026-02-05  
**Phase:** 03-methods

---

## 1. Variable Summary

| Category | Count | Description |
|---|---|---|
| Outcome | 1 | Sleep duration (categorical: short/recommended/long) |
| Primary Exposures | 15 | Dietary nutrient intakes from 24-hour recall |
| Covariates | 7 | Sociodemographic and anthropometric |
| Survey Design | 4 | Weights, strata, PSU, dietary recall status |
| Exclusion Flags | 1 | Pregnancy status |
| **Total** | **28** | |

---

## 2. Outcome Variable

| # | NHANES Variable | Human-Readable Label | Source Dataset | Data Type | Unit | Role | Operationalization |
|---|---|---|---|---|---|---|---|
| 1 | SLD010H | Sleep Duration (weekday hours/night) | SLQ_{H,I,J} | Continuous -> Categorical | hours | **Outcome** | Short (<7h) = 1; Recommended (7-9h) = 2 [reference]; Long (>9h) = 3. Valid range: 2-11. Exclude 77 (Refused), 99 (Don't know), and missing. |

---

## 3. Primary Exposure Variables (Dietary Nutrients)

All nutrient variables are from the Dietary Interview - Total Nutrient Intakes, Day 1 (DR1TOT_{H,I,J}). These represent total dietary intake from food and beverages consumed on the 24-hour recall day.

| # | NHANES Variable | Human-Readable Label | Data Type | Unit | Role | Notes |
|---|---|---|---|---|---|---|
| 2 | DR1TKCAL | Total Energy Intake | Continuous | kcal | **Exposure** | Also used for energy adjustment in other nutrient models |
| 3 | DR1TPROT | Total Protein Intake | Continuous | g | **Exposure** | Contains tryptophan precursor for serotonin/melatonin |
| 4 | DR1TCARB | Total Carbohydrate Intake | Continuous | g | **Exposure** | Facilitates tryptophan transport across BBB |
| 5 | DR1TSUGR | Total Sugar Intake | Continuous | g | **Exposure** | Key variable for H4 (U-shaped hypothesis) |
| 6 | DR1TFIBE | Total Dietary Fiber Intake | Continuous | g | **Exposure** | Key variable for H2 |
| 7 | DR1TTFAT | Total Fat Intake | Continuous | g | **Exposure** | Total dietary fat from food |
| 8 | DR1TSFAT | Total Saturated Fatty Acid Intake | Continuous | g | **Exposure** | Key variable for H7; pro-inflammatory |
| 9 | DR1TCAFF | Caffeine Intake | Continuous | mg | **Exposure** | Key variable for H1; adenosine receptor antagonist |
| 10 | DR1TVD | Vitamin D (D2 + D3) Intake | Continuous | mcg | **Exposure** | Key variable for H3; circadian regulation |
| 11 | DR1TMAGN | Magnesium Intake | Continuous | mg | **Exposure** | Key variable for H3; GABAergic signaling |
| 12 | DR1TVB6 | Vitamin B6 Intake | Continuous | mg | **Exposure** | Neurotransmitter synthesis cofactor |
| 13 | DR1TVB12 | Vitamin B12 Intake | Continuous | mcg | **Exposure** | Circadian rhythm regulation |
| 14 | DR1TIRON | Iron Intake | Continuous | mg | **Exposure** | Restless legs syndrome; dopamine synthesis |
| 15 | DR1TCALC | Calcium Intake | Continuous | mg | **Exposure** | Melatonin production cofactor |
| 16 | DR1TZINC | Zinc Intake | Continuous | mg | **Exposure** | Sleep quality regulation |

### Nutrient Standardization for Analysis

For the primary multinomial logistic regression:
- Continuous nutrients will be modeled per **standard deviation (SD) increase** to enable direct comparison of effect sizes across nutrients with different scales.
- Additionally, each nutrient will be categorized into **quartiles** (Q1-Q4) based on the weighted distribution, with Q1 as the reference category. P-for-trend will be computed using the quartile median as a continuous variable.

### Energy Adjustment

- When a specific nutrient is the primary exposure (e.g., fiber), total energy intake (DR1TKCAL) will be included as a covariate in the model (standard method).
- When total energy is the exposure (H6), individual macronutrients will not be included to avoid collinearity.
- Sensitivity analysis: Residual method (regress nutrient on total energy, use residuals as the energy-adjusted nutrient variable).

---

## 4. Covariate Variables

### 4.1 Sociodemographic Covariates (from DEMO_{H,I,J})

| # | NHANES Variable | Human-Readable Label | Data Type | Coding / Categories | Role | Notes |
|---|---|---|---|---|---|---|
| 17 | RIDAGEYR | Age at Screening | Continuous | 20-80 years (topcoded at 80) | **Covariate** | Also categorized for subgroup analysis: 20-39, 40-59, 60+ |
| 18 | RIAGENDR | Sex | Categorical (binary) | 1 = Male, 2 = Female | **Covariate** | Also effect modifier (H5) |
| 19 | RIDRETH3 | Race/Ethnicity (with NH Asian) | Categorical (6 levels) | 1 = Mexican American, 2 = Other Hispanic, 3 = Non-Hispanic White, 4 = Non-Hispanic Black, 6 = Non-Hispanic Asian, 7 = Other/Multi-Racial | **Covariate** | Collapsed for analysis: 1+2 -> Hispanic; keep 3, 4, 6; 7 -> Other/Multi-Racial. Also effect modifier (H5). |
| 20 | DMDEDUC2 | Education Level (Adults 20+) | Categorical (5 levels) | 1 = Less than 9th grade, 2 = 9-11th grade (no diploma), 3 = HS graduate/GED, 4 = Some college/AA degree, 5 = College graduate or above | **Covariate** | Exclude 7 (Refused), 9 (Don't know). May collapse 1+2 if <5% combined. |
| 21 | INDFMPIR | Family Income-to-Poverty Ratio | Continuous | Range: 0 to 5 (capped) | **Covariate** | Alternatively categorized: <1.0 (below poverty), 1.0-1.99, 2.0-3.99, 4.0+. Missing values are common (~10%). |
| 22 | DMDMARTL | Marital Status | Categorical (6 levels) | 1 = Married, 2 = Widowed, 3 = Divorced, 4 = Separated, 5 = Never married, 6 = Living with partner | **Covariate** | May collapse into: Married/partnered (1+6), Previously married (2+3+4), Never married (5). Exclude 77, 99. |

### 4.2 Anthropometric Covariate (from BMX_{H,I,J})

| # | NHANES Variable | Human-Readable Label | Data Type | Unit | Role | Notes |
|---|---|---|---|---|---|---|
| 23 | BMXBMI | Body Mass Index | Continuous | kg/m^2 | **Covariate** | Also used for BMI-stratified sensitivity analysis: Normal (<25), Overweight (25-29.9), Obese (30+) |

---

## 5. Survey Design Variables

| # | NHANES Variable | Human-Readable Label | Source | Role | Adjustment for 3-Cycle Pooling |
|---|---|---|---|---|---|
| 24 | WTMEC2YR | MEC Exam 2-Year Sample Weight | DEMO_{H,I,J} | **Design weight (secondary)** | Divide by 3: WTMEC2YR_pooled = WTMEC2YR / 3 |
| 25 | WTDRD1 | Dietary Day 1 Sample Weight | DR1TOT_{H,I,J} | **Design weight (primary)** | Divide by 3: WTDRD1_pooled = WTDRD1 / 3 |
| 26 | SDMVPSU | Masked Variance Pseudo-PSU | DEMO_{H,I,J} | **Cluster variable** | No adjustment needed |
| 27 | SDMVSTRA | Masked Variance Pseudo-Stratum | DEMO_{H,I,J} | **Strata variable** | No adjustment needed |

---

## 6. Exclusion and Filter Variables

| # | NHANES Variable | Human-Readable Label | Source | Role | Filter Condition |
|---|---|---|---|---|---|
| 28 | RIDEXPRG | Pregnancy Status at Exam | DEMO_{H,I,J} | **Exclusion flag** | Exclude if RIDEXPRG == 1 (pregnant). Keep 2 (not pregnant), 3 (cannot determine), missing. |
| -- | DR1DRSTZ | Dietary Recall Status | DR1TOT_{H,I,J} | **Inclusion filter** | Include only DR1DRSTZ == 1 (reliable and met minimum criteria) |
| -- | RIDSTATR | Interview/Examination Status | DEMO_{H,I,J} | **Inclusion filter** | Include only RIDSTATR == 2 (both interviewed and MEC examined) |
| -- | RIDAGEYR | Age at Screening | DEMO_{H,I,J} | **Inclusion filter** | Include only RIDAGEYR >= 20 |

---

## 7. Derived Variables (Computed During Analysis)

| Derived Variable | Human-Readable Label | Derivation | Type |
|---|---|---|---|
| sleep_category | Sleep Duration Category | From SLD010H: <7h = "Short", 7-9h = "Recommended", >9h = "Long" | Categorical (3 levels) |
| age_group | Age Group | From RIDAGEYR: 20-39 = "Young adult", 40-59 = "Middle-aged", 60+ = "Older adult" | Categorical (3 levels) |
| race_collapsed | Race/Ethnicity (Collapsed) | From RIDRETH3: 1+2 = "Hispanic", 3 = "NH White", 4 = "NH Black", 6 = "NH Asian", 7 = "Other/Multi-Racial" | Categorical (5 levels) |
| education_collapsed | Education Level (Collapsed) | From DMDEDUC2: 1+2 = "Less than HS", 3 = "HS graduate/GED", 4 = "Some college", 5 = "College graduate+" | Categorical (4 levels) |
| marital_collapsed | Marital Status (Collapsed) | From DMDMARTL: 1+6 = "Married/Partnered", 2+3+4 = "Previously married", 5 = "Never married" | Categorical (3 levels) |
| bmi_category | BMI Category | From BMXBMI: <25 = "Normal", 25-29.9 = "Overweight", 30+ = "Obese" | Categorical (3 levels) |
| WTDRD1_pooled | Pooled Dietary Day 1 Weight | WTDRD1 / 3 | Continuous |
| WTMEC2YR_pooled | Pooled MEC Exam Weight | WTMEC2YR / 3 | Continuous |
| energy_extreme_flag | Extreme Energy Intake Flag | Female: DR1TKCAL <500 or >5000; Male: DR1TKCAL <500 or >8000 | Binary (exclude if flagged) |

---

## 8. Dataset-to-Cycle Mapping

All datasets are confirmed available in both `Processed Data/Data/` and `Processed Data/Doc/` for cycles H, I, and J.

| Dataset | Cycle H (2013-14) | Cycle I (2015-16) | Cycle J (2017-18) | Data File | Metadata | Dictionary |
|---|---|---|---|---|---|---|
| Sleep Disorders | SLQ_H | SLQ_I | SLQ_J | Yes | Yes | Yes |
| Dietary Intake (Day 1) | DR1TOT_H | DR1TOT_I | DR1TOT_J | Yes | Yes | Yes |
| Demographics | DEMO_H | DEMO_I | DEMO_J | Yes | Yes | Yes |
| Body Measures | BMX_H | BMX_I | BMX_J | Yes | Yes | Yes |

---

## 9. Missing Data Strategy

| Variable | Expected Missingness | Handling |
|---|---|---|
| SLD010H (Sleep Duration) | Low (~1-2%); 77/99 coded as refused/don't know | Exclude observations with missing/refused/don't know |
| Dietary nutrients (DR1T*) | Low for participants with DR1DRSTZ==1 (<1%) | Exclude observations with missing nutrient values |
| BMXBMI | Moderate (~3-5%) | Multiple imputation or complete-case analysis with sensitivity check |
| INDFMPIR | Moderate (~8-12%) | Create missing indicator category; sensitivity analysis with complete cases |
| DMDEDUC2 | Low (~1-2%); 7/9 coded as refused/don't know | Exclude observations with refused/don't know |
| DMDMARTL | Low (~1%) | Exclude observations with refused/don't know |
| RIDEXPRG | Moderate for women 20-44; missing for men and women outside age range | Only relevant for exclusion; missing treated as not pregnant |

Primary approach: **Complete-case analysis** for core variables (sleep, nutrients, age, sex, race/ethnicity), with sensitivity analysis comparing results when missing covariates (BMI, income, education) are handled via multiple imputation.

---

## 10. Outlier Removal Protocol

Per study protocol requirements:

1. **Continuous variable screening:** Compute z-scores for all continuous variables (RIDAGEYR, BMXBMI, INDFMPIR, all 15 nutrient variables).
2. **Strict outlier rule:** Remove observations with |z| > 4 on **any** continuous variable.
3. **Document removals:** Record the number of observations removed at this step for inclusion in the STROBE flow diagram.
4. **Energy-specific screening:** Additionally apply the sex-specific energy exclusion (Women: <500 or >5000 kcal; Men: <500 or >8000 kcal) before z-score screening.
5. **Categorical variable screening:** Verify each level of categorical covariates has >= 5% of observations. Combine or exclude levels with < 5% membership. Document all collapsing decisions.

---

## 11. Collinearity Assessment

Several nutrient variables are expected to be moderately to highly correlated (e.g., total energy with macronutrients; calcium with magnesium; carbohydrates with sugar). To address this:

1. Compute a weighted Pearson correlation matrix among all 15 nutrient variables.
2. Flag variable pairs with |r| > 0.70.
3. Model nutrients individually (not simultaneously) in separate regression models to avoid multicollinearity.
4. Report Variance Inflation Factors (VIF) for the fully adjusted covariate-only model (demographics + BMI + energy) to confirm no collinearity issues among covariates.
5. In sensitivity analysis, model nutrients as energy-adjusted residuals to reduce correlations.
