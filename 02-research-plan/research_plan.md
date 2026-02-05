# Research Plan: Dietary Nutrient Intake and Sleep Duration Among U.S. Adults

**Study:** diet-sleep-nutrients-2026-02-05  
**Date:** 2026-02-05  
**Phase:** 02-research-plan  
**Status:** Complete

---

## 1. Study Title

**Dietary Nutrient Intake and Sleep Duration Among U.S. Adults: A Cross-Sectional Analysis of NHANES 2013-2018**

---

## 2. Study Design Overview

This study employs a cross-sectional, observational design using pooled data from three consecutive cycles of the National Health and Nutrition Examination Survey (NHANES): 2013-2014 (cycle H), 2015-2016 (cycle I), and 2017-2018 (cycle J). The analysis leverages the complex, multistage probability sampling design of NHANES to produce nationally representative estimates for the civilian, non-institutionalized U.S. adult population aged 20 years and older.

The primary analytic approach examines associations between dietary nutrient intake (from 24-hour dietary recall, Day 1) and self-reported sleep duration, categorized into three groups: short sleep (<7 hours/night), recommended sleep (7-9 hours/night), and long sleep (>9 hours/night). These categories are based on the American Academy of Sleep Medicine and Sleep Research Society consensus recommendations. All analyses will incorporate NHANES survey design elements (strata, primary sampling units, and adjusted sampling weights) to account for differential probabilities of selection and ensure nationally representative inference.

---

## 3. Research Question

**Primary:** What is the association between dietary nutrient intake patterns and sleep duration among U.S. adults, and do specific macronutrient and micronutrient profiles differ across sleep duration categories?

**Secondary:**
1. Which individual dietary nutrients (caffeine, total sugars, dietary fiber, magnesium, vitamin D, B vitamins, calcium, iron, zinc) are independently associated with sleep duration after adjusting for sociodemographic and anthropometric confounders?
2. Do the associations between dietary nutrient intake and sleep duration differ by sex, race/ethnicity, or age group?
3. Are there nonlinear (e.g., U-shaped or threshold) relationships between specific nutrient intakes and the probability of short or long sleep?

---

## 4. Objectives

1. **Descriptive objective:** Characterize dietary nutrient intake patterns (total energy, macronutrients, key micronutrients, and caffeine) across three sleep duration categories (short: <7h, recommended: 7-9h, long: >9h) among U.S. adults aged 20+, providing nationally representative weighted estimates.

2. **Associative objective:** Examine whether specific nutrients -- caffeine, total sugars, dietary fiber, magnesium, vitamin D, vitamin B6, vitamin B12, iron, calcium, and zinc -- are independently associated with sleep duration category after adjusting for age, sex, race/ethnicity, education, family income-to-poverty ratio, BMI, and total energy intake.

3. **Effect modification objective:** Assess whether the direction or magnitude of nutrient-sleep associations is modified by sex (male vs. female) and race/ethnicity (Non-Hispanic White, Non-Hispanic Black, Hispanic, Non-Hispanic Asian, Other/Multiracial).

4. **Methodological objective:** Provide STROBE-compliant documentation of participant selection, exclusion criteria, and analytic sample derivation, with a detailed flow diagram.

---

## 5. Hypotheses

### Primary Hypotheses

**H1: Caffeine intake and short sleep duration.**  
Higher dietary caffeine intake (mg/day) is associated with increased odds of short sleep (<7 hours/night) relative to recommended sleep (7-9 hours/night), after adjustment for sociodemographic and anthropometric covariates and total energy intake.  
*Rationale:* Caffeine is an adenosine receptor antagonist that promotes wakefulness and delays sleep onset. Epidemiological evidence consistently links habitual high caffeine consumption with reduced total sleep time (Clark & Landolt, 2017; Sanchez-Ortuno et al., 2005).

**H2: Dietary fiber intake and recommended sleep duration.**  
Higher dietary fiber intake (g/day) is associated with increased odds of recommended sleep (7-9 hours/night) relative to both short and long sleep, after adjustment for covariates.  
*Rationale:* Controlled feeding studies demonstrate that greater fiber intake predicts more slow-wave (deep) sleep (St-Onge et al., 2016). NHANES analyses corroborate an inverse association between fiber and sleep disorders (Chen et al., 2024, OR=0.76 for highest vs. lowest quartile).

**H3: Magnesium and vitamin D intake and recommended sleep duration.**  
Higher dietary magnesium (mg/day) and vitamin D (mcg/day) intakes are independently associated with increased odds of recommended sleep (7-9 hours/night) relative to short sleep, after adjustment for covariates.  
*Rationale:* Magnesium supports GABAergic signaling and melatonin synthesis. Zhao et al. (2025) demonstrated a positive association between dietary magnesium and normal sleep duration (OR=1.07) in NHANES 2009-2018. Vitamin D receptors in hypothalamic and brainstem sleep-regulatory regions influence circadian function and serotonin synthesis (Piovezan et al., 2017; Chan & Lo, 2022).

**H4: Total sugar intake and U-shaped association with sleep duration.**  
Higher total sugar intake (g/day) is associated with increased odds of both short sleep (<7 hours) and long sleep (>9 hours) relative to recommended sleep (7-9 hours), consistent with a U-shaped relationship.  
*Rationale:* Excess sugar intake promotes systemic inflammation and metabolic disruption. Tian et al. (2025) identified U-shaped associations between sugar intake and sleep disorders, with inflection points at approximately 140g/day. St-Onge et al. (2016) found that higher sugar intake was associated with more nighttime arousals.

**H5: Effect modification by sex and race/ethnicity.**  
The associations between dietary nutrient intake and sleep duration differ significantly by sex and race/ethnicity. Specifically: (a) women will show stronger associations between micronutrient inadequacy (magnesium, vitamin D, calcium) and short sleep compared to men; (b) Non-Hispanic Black adults will show stronger caffeine-short sleep associations due to known disparities in both caffeine consumption patterns and short sleep prevalence.  
*Rationale:* Ikonte et al. (2019) demonstrated that women with short sleep had inadequate intake of seven micronutrients compared to only vitamin D inadequacy in men. Whinnery et al. (2014) and Feinstein et al. (2020) documented significant racial/ethnic disparities in sleep duration.

### Secondary Hypotheses

**H6: Higher total energy intake is associated with short sleep duration.**  
Higher total daily energy intake (kcal/day) is associated with increased odds of short sleep relative to recommended sleep, independent of BMI and individual nutrient intakes.  
*Rationale:* Short sleep increases hunger hormones (ghrelin) and may promote compensatory overconsumption; conversely, energy-dense diets may disrupt sleep architecture through inflammatory and metabolic mechanisms (Vujovic et al., 2022).

**H7: Higher saturated fat intake is associated with poorer sleep.**  
Higher saturated fat intake (g/day) is associated with increased odds of short sleep relative to recommended sleep, after controlling for total energy intake and other covariates.  
*Rationale:* Saturated fat reduces slow-wave sleep and increases nighttime arousals in controlled feeding studies (St-Onge et al., 2016). Pro-inflammatory properties of saturated fat may disrupt sleep architecture through cytokine-mediated pathways.

---

## 6. NHANES Datasets and Eligible Cycles

### 6.1 Required Datasets

All datasets below have been verified to exist in both `Processed Data/Data/` (CSV data files) and `Processed Data/Doc/` (metadata and dictionary files).

| Dataset Prefix | Description | Suffixes (Cycles) | Role |
|---|---|---|---|
| **SLQ** | Sleep Disorders Questionnaire | H (2013-14), I (2015-16), J (2017-18) | Outcome (sleep duration) |
| **DR1TOT** | Dietary Interview - Total Nutrient Intakes, Day 1 | H (2013-14), I (2015-16), J (2017-18) | Exposure (nutrient intakes) |
| **DEMO** | Demographics & Sample Weights | H (2013-14), I (2015-16), J (2017-18) | Covariates & survey design |
| **BMX** | Body Measures | H (2013-14), I (2015-16), J (2017-18) | Covariate (BMI) |

### 6.2 Merge Strategy

All datasets will be merged by the unique participant identifier `SEQN` within each cycle. Data from the three cycles will be appended (row-stacked) after merging, with survey weights adjusted for 3-cycle pooling (`WTMEC2YR / 3`). Dietary Day 1 sample weight (`WTDRD1`) will be used as the primary analysis weight since the dietary recall is the primary exposure; this will also be divided by 3 for the 3-cycle pooled analysis.

**Merge order:**
1. DEMO_{H,I,J} (base; provides SEQN, demographics, survey design variables)
2. Left-join SLQ_{H,I,J} on SEQN (outcome)
3. Left-join DR1TOT_{H,I,J} on SEQN (exposure)
4. Left-join BMX_{H,I,J} on SEQN (covariate)

---

## 7. Study Population and Eligibility Criteria

### 7.1 Inclusion Criteria

1. **Age:** Adults aged 20 years and older at time of screening (RIDAGEYR >= 20)
2. **Interview and exam status:** Both interviewed and MEC examined (RIDSTATR == 2)
3. **Dietary recall status:** Complete and reliable Day 1 dietary recall (DR1DRSTZ == 1)
4. **Sleep data:** Valid sleep duration reported (SLD010H between 2 and 11 hours, inclusive; values of 77 [refused] and 99 [don't know] are excluded)

### 7.2 Exclusion Criteria

1. **Pregnancy:** Females currently pregnant at exam (RIDEXPRG == 1) -- pregnancy alters both dietary needs and sleep patterns
2. **Extreme energy intakes:** Implausible energy intake values based on sex-specific thresholds:
   - Women: DR1TKCAL < 500 or DR1TKCAL > 5,000 kcal/day
   - Men: DR1TKCAL < 500 or DR1TKCAL > 8,000 kcal/day
3. **Age exclusion:** Participants aged < 20 years (dietary patterns and sleep needs differ substantially in children/adolescents)

### 7.3 Expected Sample Size

Based on published NHANES cycle sizes:
- Each cycle provides approximately 5,000-6,000 adults aged 20+ with MEC exam
- Across 3 cycles: approximately 15,000-18,000 total
- After applying dietary recall completeness and sleep data filters: approximately 12,000-15,000 eligible participants
- After exclusions (pregnancy, extreme energy): estimated final analytic sample of approximately 11,000-14,000

### 7.4 STROBE Flow Diagram

A STROBE-compliant flow diagram will be constructed during the analysis phase documenting:
- Total NHANES participants across all three cycles
- Exclusions at each step (age < 20, missing/incomplete MEC exam, unreliable dietary recall, missing sleep data, pregnancy, extreme energy intake)
- Outlier exclusions (|z| > 4 on continuous variables)
- Categorical level exclusions (< 5% membership)
- Final analytic sample size with breakdown by sleep duration category

---

## 8. Variable Specification

### 8.1 Primary Outcome Variable

| Variable | NHANES Name | Source | Description | Type | Operationalization |
|---|---|---|---|---|---|
| Sleep Duration (hours/night) | SLD010H | SLQ | Usual hours of sleep on weekdays/workdays | Continuous -> Categorical | Short (<7h), Recommended (7-9h), Long (>9h) |

### 8.2 Primary Exposure Variables (Dietary Nutrients from DR1TOT)

| Variable | NHANES Name | Source | Description | Unit | Type |
|---|---|---|---|---|---|
| Total Energy Intake | DR1TKCAL | DR1TOT | Total energy intake, Day 1 | kcal | Continuous |
| Protein | DR1TPROT | DR1TOT | Total protein intake, Day 1 | g | Continuous |
| Carbohydrates | DR1TCARB | DR1TOT | Total carbohydrate intake, Day 1 | g | Continuous |
| Total Sugars | DR1TSUGR | DR1TOT | Total sugar intake, Day 1 | g | Continuous |
| Dietary Fiber | DR1TFIBE | DR1TOT | Total dietary fiber intake, Day 1 | g | Continuous |
| Total Fat | DR1TTFAT | DR1TOT | Total fat intake, Day 1 | g | Continuous |
| Saturated Fat | DR1TSFAT | DR1TOT | Total saturated fatty acid intake, Day 1 | g | Continuous |
| Caffeine | DR1TCAFF | DR1TOT | Total caffeine intake, Day 1 | mg | Continuous |
| Vitamin D (D2+D3) | DR1TVD | DR1TOT | Total vitamin D intake, Day 1 | mcg | Continuous |
| Magnesium | DR1TMAGN | DR1TOT | Total magnesium intake, Day 1 | mg | Continuous |
| Vitamin B6 | DR1TVB6 | DR1TOT | Total vitamin B6 intake, Day 1 | mg | Continuous |
| Vitamin B12 | DR1TVB12 | DR1TOT | Total vitamin B12 intake, Day 1 | mcg | Continuous |
| Iron | DR1TIRON | DR1TOT | Total iron intake, Day 1 | mg | Continuous |
| Calcium | DR1TCALC | DR1TOT | Total calcium intake, Day 1 | mg | Continuous |
| Zinc | DR1TZINC | DR1TOT | Total zinc intake, Day 1 | mg | Continuous |

### 8.3 Covariates

| Variable | NHANES Name | Source | Description | Type | Coding |
|---|---|---|---|---|---|
| Age | RIDAGEYR | DEMO | Age in years at screening (topcoded at 80) | Continuous | Years |
| Sex | RIAGENDR | DEMO | Gender of participant | Categorical | 1=Male, 2=Female |
| Race/Ethnicity | RIDRETH3 | DEMO | Race/Hispanic origin with NH Asian | Categorical | 1=Mexican American, 2=Other Hispanic, 3=NH White, 4=NH Black, 6=NH Asian, 7=Other/Multi-Racial |
| Education Level | DMDEDUC2 | DEMO | Education level, adults 20+ | Categorical | 1=Less than 9th grade, 2=9-11th grade, 3=HS grad/GED, 4=Some college/AA, 5=College graduate+ |
| Family Income-to-Poverty Ratio | INDFMPIR | DEMO | Ratio of family income to poverty guidelines | Continuous | 0 to 5 (capped at 5) |
| Marital Status | DMDMARTL | DEMO | Marital status | Categorical | 1=Married, 2=Widowed, 3=Divorced, 4=Separated, 5=Never married, 6=Living with partner |
| BMI | BMXBMI | BMX | Body Mass Index | Continuous | kg/m^2 |
| Pregnancy Status | RIDEXPRG | DEMO | Pregnancy status at exam | Categorical | 1=Pregnant (exclude), 2=Not pregnant, 3=Cannot determine |

### 8.4 Survey Design Variables

| Variable | NHANES Name | Source | Description | Adjustment |
|---|---|---|---|---|
| MEC Exam Weight (2-year) | WTMEC2YR | DEMO | MEC exam 2-year sample weight | Divide by 3 for pooling |
| Dietary Day 1 Weight | WTDRD1 | DR1TOT | Dietary recall Day 1 sample weight | Divide by 3 for pooling (primary weight) |
| Masked Variance PSU | SDMVPSU | DEMO | Primary sampling unit for variance estimation | Use as cluster variable |
| Masked Variance Stratum | SDMVSTRA | DEMO | Stratum for variance estimation | Use as strata variable |
| Dietary Recall Status | DR1DRSTZ | DR1TOT | Dietary recall quality indicator | Filter: keep only status = 1 |

---

## 9. Analytic Framework

### 9.1 Phase 1: Data Preparation

1. **Data loading and merging:** Load CSV files for each cycle (H, I, J) for all four dataset prefixes. Merge within-cycle on SEQN. Append across cycles.
2. **Eligibility filtering:** Apply all inclusion/exclusion criteria sequentially, documenting counts at each step for the STROBE flow diagram.
3. **Variable construction:**
   - Create sleep duration categories: Short (<7h), Recommended (7-9h), Long (>9h)
   - Compute 3-cycle pooled weights: WTDRD1_pooled = WTDRD1 / 3
   - Derive age group categories for subgroup analysis: 20-39, 40-59, 60+
   - Collapse race/ethnicity: Mexican American + Other Hispanic -> Hispanic; keep NH White, NH Black, NH Asian, Other/Multi-Racial
4. **Outlier screening:** For all continuous variables (nutrients, BMI, age, income-poverty ratio), compute z-scores and remove observations with |z| > 4 on any continuous variable.
5. **Categorical variable screening:** For all categorical covariates, verify that each level has >= 5% of observations; combine or exclude levels with < 5% membership.

### 9.2 Phase 2: Descriptive Statistics

1. **Weighted prevalence of sleep duration categories:** Estimate nationally representative prevalence (with 95% CIs) of short, recommended, and long sleep.
2. **Demographic characteristics by sleep category:** Survey-weighted means (continuous variables) and proportions (categorical variables) with standard errors, stratified by sleep duration category. Report as Table 1.
3. **Nutrient intake distributions by sleep category:** Survey-weighted means and standard errors for all 15 dietary nutrient variables, stratified by sleep duration category. Test for differences using survey-weighted ANOVA (continuous) and chi-square tests (categorical).
4. **Correlation matrix:** Pearson correlation matrix among nutrient variables to assess multicollinearity (flag r > 0.70 pairs for potential model adjustment).

### 9.3 Phase 3: Primary Analysis -- Multinomial Logistic Regression

**Model specification:** Survey-weighted multinomial logistic regression with sleep duration category (3 levels: short, recommended [reference], long) as the outcome.

**Model building strategy:**
- **Model 1 (Unadjusted):** Each nutrient entered individually as the sole predictor.
- **Model 2 (Demographic-adjusted):** Nutrient + age + sex + race/ethnicity + education + income-to-poverty ratio + marital status.
- **Model 3 (Fully adjusted):** Model 2 + BMI + total energy intake (for non-energy nutrient models; energy intake is not adjusted for total energy when it is the exposure).

**Key nutrients modeled separately (not simultaneously) to avoid multicollinearity:** Caffeine, total sugars, dietary fiber, magnesium, vitamin D, vitamin B6, vitamin B12, iron, calcium, zinc, protein, total fat, saturated fat.

**Result reporting:** Odds ratios (OR) with 95% confidence intervals per standard-deviation increase in nutrient intake, and per quartile of intake. P-values for linear trend across quartiles.

### 9.4 Phase 4: Nonlinear Dose-Response Assessment

For key nutrients showing significant associations in Phase 3 (expected: caffeine, sugar, fiber, magnesium, vitamin D):
- Fit restricted cubic spline (RCS) models with 3 or 4 knots (at percentiles 10th, 50th, 90th or 5th, 35th, 65th, 95th) within the multinomial logistic framework.
- Test for nonlinearity using a likelihood ratio test comparing the spline model to the linear model.
- Generate dose-response curves plotting predicted probability of short sleep and long sleep across the range of each nutrient intake.
- Specifically test for U-shaped association between total sugar and sleep duration (H4).

### 9.5 Phase 5: Subgroup and Interaction Analyses

1. **Sex-stratified models:** Repeat the fully adjusted multinomial logistic regression (Model 3) separately for males and females. Test for sex-by-nutrient interaction by adding cross-product terms to the full-sample model.
2. **Race/ethnicity-stratified models:** Repeat Model 3 separately for each racial/ethnic group with sufficient sample size (NH White, NH Black, Hispanic, NH Asian). Test for race-by-nutrient interaction terms.
3. **Age-stratified models:** Repeat Model 3 for age groups 20-39, 40-59, 60+.
4. **Statistical testing of interactions:** Report p-values for multiplicative interaction terms (nutrient x modifier) in the full model. Use Bonferroni correction for multiple comparisons within each modifier category.

### 9.6 Phase 6: Sensitivity Analyses

1. **Alternate sleep cutpoints:** Repeat primary analysis using alternative definitions of short sleep (<6h) and long sleep (>10h).
2. **Energy-adjusted nutrients:** Use the residual method (Willett, 1997) to compute energy-adjusted nutrient intakes and repeat primary models.
3. **Two-day dietary average:** For participants with two complete dietary recalls, compute 2-day average nutrient intakes and repeat primary analysis using WTDR2D weight.
4. **BMI stratification:** Repeat primary analysis stratified by BMI category (normal: <25, overweight: 25-29.9, obese: 30+).
5. **Excluding extreme sleep values:** Repeat analysis excluding participants reporting exactly 2 or exactly 11 hours of sleep (boundary values).

---

## 10. Survey Design Considerations

### 10.1 Weight Selection

- **Primary weight:** WTDRD1 (dietary day 1 sample weight), divided by 3 for 3-cycle pooling. This weight is appropriate because the dietary recall is the component that most restricts the analytic sample.
- **Alternative:** WTMEC2YR / 3 will be compared in sensitivity analysis. The dietary weight is preferred because it accounts for nonresponse to the dietary recall specifically.

### 10.2 Variance Estimation

- Taylor series linearization using SDMVSTRA (strata) and SDMVPSU (cluster/PSU) variables.
- Implemented via Python's `statsmodels` survey-weighted regression capabilities or `linearmodels` package.
- Degrees of freedom: based on number of PSUs minus number of strata.

### 10.3 Multi-Cycle Pooling

Per NHANES analytic guidelines for combining 3 two-year cycles:
- Divide 2-year weights by 3 to create 6-year weights
- Use the same SDMVPSU and SDMVSTRA variables (they are designed for pooling)
- Appending data does not require additional adjustments beyond weight division

---

## 11. Statistical Software and Implementation

All analyses will be conducted in Python 3.x within the `nhanes-analysis-vault` Docker container. Key packages:
- **pandas:** Data manipulation and merging
- **numpy:** Numerical computations, z-score calculations
- **scipy:** Statistical tests (chi-square, ANOVA)
- **statsmodels:** Survey-weighted regression, multinomial logistic regression
- **matplotlib / seaborn:** Figure generation (300 DPI)
- **lifelines or patsy:** For restricted cubic spline transformations

---

## 12. Expected Outputs

### Tables
1. **Table 1:** Weighted demographic and health characteristics by sleep duration category
2. **Table 2:** Weighted mean nutrient intakes by sleep duration category
3. **Table 3:** Multinomial logistic regression results (ORs, 95% CIs) for each nutrient -- short sleep vs. recommended (Models 1-3)
4. **Table 4:** Multinomial logistic regression results -- long sleep vs. recommended (Models 1-3)
5. **Table 5:** Sex-stratified results for key nutrients (interaction p-values)
6. **Table S1:** Race/ethnicity-stratified results for key nutrients
7. **Table S2:** Sensitivity analysis results

### Figures
1. **Figure 1:** STROBE participant flow diagram
2. **Figure 2:** Forest plot of adjusted ORs for short sleep by nutrient (fully adjusted model)
3. **Figure 3:** Forest plot of adjusted ORs for long sleep by nutrient (fully adjusted model)
4. **Figure 4:** Restricted cubic spline dose-response curves for caffeine, sugar, fiber, magnesium, and vitamin D
5. **Figure 5:** Subgroup analysis forest plots (sex and race/ethnicity interaction effects)

---

## 13. Expected Contributions and Novelty

This study addresses several critical gaps identified in the literature synthesis:

1. **Comprehensive multi-nutrient analysis:** Unlike previous NHANES studies that examined nutrients in isolation, this study simultaneously analyzes 15 dietary nutrients (macronutrients, key micronutrients, and caffeine) in relation to sleep duration within a unified analytic framework, enabling direct comparison of effect sizes and mutual adjustment for correlated nutrient intakes.

2. **Updated NHANES cycles:** Most foundational diet-sleep studies relied on NHANES 2007-2008 data. This analysis uses the three most recent pre-pandemic cycles (2013-2018), capturing contemporary dietary patterns including increased processed food consumption and energy drink use.

3. **Nonlinear modeling:** Systematic assessment of nonlinear dose-response relationships using restricted cubic splines addresses the growing evidence of U-shaped and threshold associations (Tian et al., 2025; Dong & Luo, 2024) that linear models miss.

4. **Systematic effect modification testing:** Formal interaction analyses by sex and race/ethnicity will determine whether dietary recommendations for sleep health should be tailored to specific population subgroups, informing health equity initiatives.

5. **Caffeine as primary exposure and confounder:** Dual treatment of caffeine as both a primary exposure variable and a potential confounder in other nutrient analyses provides nuanced insight into its unique role in diet-sleep relationships.

6. **STROBE compliance:** Full documentation of participant selection, exclusion cascades, and analytic decisions enhances reproducibility and enables meaningful cross-study comparisons -- a limitation noted for many existing NHANES diet-sleep studies.

7. **Clinical translation:** By identifying which specific nutrients are most strongly and independently associated with sleep duration, the findings can inform targeted dietary counseling strategies for patients with sleep complaints and guide public health messaging about diet and sleep hygiene.

---

## 14. Limitations (Anticipated)

1. **Cross-sectional design:** Cannot establish causal directionality; the diet-sleep relationship is likely bidirectional.
2. **Single-day dietary recall:** Day 1 recall may not represent habitual intake. Sensitivity analysis with 2-day average partially addresses this.
3. **Self-reported sleep duration:** Subject to recall bias and social desirability; no objective sleep measures (actigraphy/polysomnography) available in NHANES.
4. **Residual confounding:** Unmeasured confounders (physical activity, alcohol use, smoking status, shift work, chronic conditions, medication use) may bias associations. Physical activity and alcohol data from PAQ and ALQ questionnaires could be incorporated in an extended analysis.
5. **Multiple comparisons:** Testing 15 nutrients across multiple models increases the risk of type I errors. Bonferroni correction and focus on a priori hypotheses will mitigate this.
6. **Supplement intake not included:** Only dietary intake from food sources is captured in DR1TOT; supplement contributions are in separate datasets (DS1TOT). This may underestimate total nutrient intake for supplemented nutrients.

---

## 15. Timeline and Phase Progression

| Phase | Description | Status |
|---|---|---|
| 01-literature | Literature search and synthesis | Complete |
| 02-research-plan | Research plan and hypotheses | **Complete** |
| 03-methods | Variable specification and methods detail | **Ready** |
| 04-analysis | Data preparation, analysis scripts, outputs | Pending |
| 05-conclusion | Discussion, interpretation, conclusions | Pending |
| manuscript | LaTeX manuscript preparation | Pending |
| presentation | 10-slide academic presentation | Pending |

---

## 16. References

See `01-literature/references.bib` for the complete bibliography of 30 DOI-verified citations supporting this research plan. Key references informing the study design include:

- Grandner et al. (2013, 2014) -- foundational NHANES nutrient-sleep mapping
- Ikonte et al. (2019) -- micronutrient adequacy and sleep across 6 NHANES cycles
- St-Onge et al. (2016) -- controlled feeding evidence for fiber, fat, and sugar effects on sleep
- Zhao et al. (2025) -- magnesium and sleep duration in NHANES
- Tian et al. (2025) -- U-shaped sugar-sleep associations
- Chen et al. (2024) -- fiber and sleep disorders in NHANES
- Clark & Landolt (2017) -- caffeine and sleep systematic review
- Whinnery et al. (2014) -- racial/ethnic sleep disparities in NHANES
