# Statistical Methods

## Dietary Nutrient Intake and Sleep Duration: A Cross-Sectional Analysis of U.S. Adults Using NHANES 2013-2018

---

## 1. Study Design and Data Source

This study employs a cross-sectional design using data from the National Health and Nutrition Examination Survey (NHANES), a nationally representative survey of the civilian, non-institutionalized U.S. population conducted by the National Center for Health Statistics (NCHS) of the Centers for Disease Control and Prevention. NHANES uses a complex, stratified, multistage probability sampling design with oversampling of certain demographic subgroups (including Hispanic persons, non-Hispanic Black persons, non-Hispanic Asian persons, older adults, and low-income individuals) to yield stable estimates across these populations.

Data from three consecutive two-year survey cycles are pooled: 2013-2014 (Cycle H), 2015-2016 (Cycle I), and 2017-2018 (Cycle J). Pooling across three cycles increases statistical power and enables more precise estimates, particularly for subgroup analyses. Survey weights are adjusted accordingly to account for the pooled design (see Section 4).

The NHANES protocol was approved by the NCHS Research Ethics Review Board, and all participants provided written informed consent.

---

## 2. Study Population

### 2.1 Eligibility Criteria

**Inclusion criteria:**
- Adults aged 20 years and older at the time of screening (RIDAGEYR >= 20)
- Both interviewed and MEC-examined (RIDSTATR == 2)
- Complete and reliable Day 1 dietary recall data (DR1DRSTZ == 1)
- Valid sleep duration data: SLD010H with values in the range 2-11 hours (excluding special codes 77 = Refused and 99 = Don't know)
- Non-zero, positive MEC examination sample weight (WTMEC2YR > 0)

**Exclusion criteria:**
- Participants under age 20 years
- Pregnant women at the time of examination (RIDEXPRG == 1, as pregnancy may alter both dietary intake and sleep patterns)
- Implausible total energy intake, defined as:
  - Females: DR1TKCAL < 500 kcal/day or DR1TKCAL > 5,000 kcal/day
  - Males: DR1TKCAL < 500 kcal/day or DR1TKCAL > 8,000 kcal/day
- Missing data on any primary exposure, outcome, or survey design variable
- Participants whose sleep duration is coded as 12 or more hours (the SLD010H top-coded value), as this may represent heterogeneous conditions including medical illness

### 2.2 STROBE Flow Diagram

A STROBE-compliant participant flow diagram will be constructed and included in the manuscript (Figure 1). The diagram will document all sequential exclusion steps from the initial pooled NHANES sample through the final analytic sample, including:

1. Total NHANES participants across the three cycles (2013-2018)
2. Exclusion counts for: age < 20 years, interview-only participants (no MEC exam), missing/unreliable dietary recall, missing/invalid sleep data, pregnancy, implausible energy intake, outlier removal (|z| > 4 on continuous variables), and missing covariates
3. Final analytic sample size with unweighted N and weighted population estimate

The STROBE diagram will be generated programmatically during the analysis phase and saved as a figure in `04-analysis/outputs/figures/`.

---

## 3. Variable Definitions

### 3.1 Primary Outcome: Sleep Duration

Sleep duration is ascertained from the Sleep Disorders questionnaire item SLD010H: *"How much sleep do you usually get at night on weekdays or workdays?"* Responses are recorded in whole hours (range: 2-11, with 12 indicating 12+ hours).

Sleep duration is categorized into three groups following National Sleep Foundation and American Academy of Sleep Medicine guidelines:

| Category | Definition | Hours |
|---|---|---|
| Short sleep | Less than recommended | < 7 hours/night |
| Recommended sleep (reference) | Within guidelines | 7-9 hours/night |
| Long sleep | Above recommended | > 9 hours/night |

The "Recommended sleep" category serves as the reference group in all regression models. This categorization aligns with current sleep health recommendations for adults (Hirshkowitz et al., 2015; Watson et al., 2015).

### 3.2 Primary Exposures: Dietary Nutrient Intakes

Dietary nutrient intakes are derived from the Day 1 24-hour dietary recall, collected in-person at the Mobile Examination Center using the USDA Automated Multiple-Pass Method (AMPM). Only recalls with a dietary recall status code of 1 (reliable and complete) are included. Nutrient values are calculated from the Total Nutrient Intakes file (DR1TOT) using the USDA Food and Nutrient Database for Dietary Studies (FNDDS) corresponding to each cycle year.

The following 15 nutrients are examined:

| Variable | Nutrient | Unit | Rationale |
|---|---|---|---|
| DR1TKCAL | Total energy intake | kcal | Confounder / denominator for nutrient density |
| DR1TPROT | Total protein | g | Amino acid precursors for neurotransmitter synthesis |
| DR1TCARB | Total carbohydrates | g | Glycemic effects on serotonin and tryptophan |
| DR1TSUGR | Total sugars | g | Rapid glycemic effects on sleep architecture |
| DR1TFIBE | Dietary fiber | g | Slow-release carbohydrate effects on sleep quality |
| DR1TTFAT | Total fat | g | Fat composition and inflammatory pathways |
| DR1TSFAT | Saturated fat | g | Pro-inflammatory effects on sleep |
| DR1TCAFF | Caffeine | mg | Adenosine receptor antagonism; circadian disruption |
| DR1TVD | Vitamin D | mcg | Vitamin D receptor expression in sleep-regulating brain regions |
| DR1TMAGN | Magnesium | mg | GABA receptor modulation; melatonin regulation |
| DR1TVB6 | Vitamin B6 | mg | Cofactor in serotonin and melatonin synthesis |
| DR1TVB12 | Vitamin B12 | mcg | Circadian rhythm regulation via melatonin |
| DR1TIRON | Iron | mg | Restless leg syndrome; dopamine metabolism |
| DR1TCALC | Calcium | mg | Tryptophan conversion and melatonin production |
| DR1TZINC | Zinc | mg | Sleep regulation via GABA and glutamate pathways |

**Nutrient density standardization:** To control for total energy intake and facilitate comparability across individuals with varying caloric consumption, all nutrients (except total energy and caffeine) will be expressed as nutrient density per 1,000 kcal:

$$\text{Nutrient density} = \frac{\text{Nutrient intake (absolute)}}{\text{DR1TKCAL}} \times 1000$$

Caffeine (mg) will be modeled as an absolute intake given its pharmacologic action is dose-dependent rather than proportional to energy intake. Total energy intake (DR1TKCAL) will be included as a separate covariate in adjusted models rather than being density-standardized.

### 3.3 Covariates

Covariates were selected a priori based on established associations with both dietary intake and sleep duration in the epidemiologic literature:

| Variable | Description | Source | Coding |
|---|---|---|---|
| RIDAGEYR | Age at screening | DEMO | Continuous (years); top-coded at 80 |
| RIAGENDR | Sex | DEMO | Categorical: 1 = Male, 2 = Female |
| RIDRETH3 | Race/Hispanic origin (with Asian) | DEMO | Categorical: 1 = Mexican American, 2 = Other Hispanic, 3 = Non-Hispanic White, 4 = Non-Hispanic Black, 6 = Non-Hispanic Asian, 7 = Other/Multi-Racial |
| DMDEDUC2 | Education level (adults 20+) | DEMO | Categorical: 1 = Less than 9th grade, 2 = 9-11th grade, 3 = High school/GED, 4 = Some college/AA, 5 = College graduate or above |
| INDFMPIR | Family income-to-poverty ratio | DEMO | Continuous (ratio 0-5; top-coded at 5) |
| BMXBMI | Body mass index | BMX | Continuous (kg/m^2) |

**Covariate handling notes:**

- **Age:** Modeled as a continuous variable. Quadratic age term (age-squared) will be tested for non-linearity in the relationship between age and sleep duration. If the quadratic term is not significant at alpha = 0.10, only the linear term will be retained.
- **Race/ethnicity:** The RIDRETH3 variable is used (rather than RIDRETH1) to enable separate estimation for Non-Hispanic Asian participants, reflecting the NHANES oversampling design initiated in 2011-2012. Categories with < 5% prevalence will be assessed; the "Other/Multi-Racial" category (code 7) will be retained if its sample size is sufficient for stable estimation, but may be collapsed or excluded if it falls below the 5% threshold.
- **Education:** Modeled as a categorical variable with 5 levels. Levels with < 5% membership will be collapsed with an adjacent level.
- **Income-to-poverty ratio:** Modeled as continuous. Values are top-coded at 5.0 in NHANES. Missing values will be handled via listwise deletion (see Section 8).
- **BMI:** Modeled as continuous in the primary analysis. A sensitivity analysis will additionally categorize BMI as underweight (< 18.5), normal weight (18.5-24.9), overweight (25.0-29.9), and obese (>= 30.0).

---

## 4. Survey Design and Sample Weights

### 4.1 Complex Survey Design Specification

All analyses account for the NHANES complex, multistage probability sampling design using the following design variables from the DEMO files:

| Design Element | Variable | Description |
|---|---|---|
| Primary Sampling Unit (cluster) | SDMVPSU | Masked variance pseudo-PSU |
| Stratum | SDMVSTRA | Masked variance pseudo-stratum |
| Sample weight | WTMEC2YR | MEC examination 2-year weight (adjusted for pooling) |

The survey design is specified using a Taylor series linearization approach for variance estimation, which is the standard method recommended by NCHS for NHANES analyses.

### 4.2 Weight Adjustment for Multi-Cycle Pooling

When combining data across K = 3 NHANES two-year survey cycles, the sample weights must be adjusted to avoid overestimating the population total. Following NHANES Analytic Guidelines for combining survey cycles, the adjusted weight is:

$$W_{adjusted} = \frac{WTMEC2YR}{3}$$

This adjustment ensures that the sum of the weights across all three cycles approximates the U.S. civilian, non-institutionalized population at a single point in time rather than triple-counting it.

**Note on dietary weights:** The NHANES documentation recommends WTDRD1 (Day 1 dietary weights) when analyzing dietary data alone, as these weights adjust for differential allocation by day of the week. However, because our analysis combines dietary data (Day 1 recall) with MEC examination data (BMI from body measures), and the sleep questionnaire was administered as part of the household interview (using interview weights), we follow NCHS guidance to use WTMEC2YR as the appropriate weight when combining interview, MEC, and dietary data where the MEC component is the most restrictive subsample. The Day 1 dietary recall status (DR1DRSTZ == 1) serves as an additional eligibility filter rather than a reweighting factor. A sensitivity analysis using WTDRD1/3 instead of WTMEC2YR/3 will be conducted to assess the robustness of findings to weight selection.

### 4.3 Domain Analysis

Subgroup analyses (e.g., by sex, race/ethnicity) are performed as domain analyses rather than by subsetting the data. This approach preserves the full survey design structure for correct standard error estimation. The full analytic sample is retained in the survey design object, and domain indicators are used to restrict estimation to subgroups of interest.

---

## 5. Statistical Analyses

### 5.1 Descriptive Statistics

Weighted descriptive statistics are computed for the overall sample and stratified by sleep duration category (Short, Recommended, Long):

- **Continuous variables:** Survey-weighted means and standard errors (SE), reported as Mean (SE). Distributions are assessed for normality; medians and interquartile ranges are reported for highly skewed variables.
- **Categorical variables:** Survey-weighted proportions and 95% confidence intervals, reported as % (95% CI).

Differences across sleep duration categories are tested using:
- **Continuous variables:** Survey-weighted ANOVA (Wald F-test adjusted for complex survey design)
- **Categorical variables:** Design-adjusted Rao-Scott chi-square test (second-order correction)

All descriptive results are presented in Table 1 of the manuscript.

### 5.2 Correlation Analysis

Pairwise Pearson correlation coefficients among all nutrient density variables are computed (survey-weighted) to assess collinearity. A correlation matrix heatmap will be generated. Pairs of nutrients with |r| > 0.70 will be flagged, and variance inflation factors (VIF) will be computed in regression models to diagnose multicollinearity. If VIF > 5 for any nutrient, alternative modeling strategies (e.g., dropping one of the collinear pair or principal component regression) will be considered.

### 5.3 Primary Analysis: Survey-Weighted Multinomial Logistic Regression

The primary analysis models the association between each nutrient (density-standardized per 1,000 kcal) and sleep duration category using survey-weighted multinomial logistic regression. The outcome variable is sleep duration category (3 levels: Short, Recommended [reference], Long).

**Model building strategy:**

Each of the 15 nutrients is modeled individually (one nutrient per model) to avoid collinearity among correlated nutrients and to isolate the independent contribution of each nutrient while adjusting for confounders. Three nested models are estimated for each nutrient:

#### Model 1: Unadjusted
$$\log\left(\frac{P(Y = k)}{P(Y = \text{Recommended})}\right) = \beta_0^{(k)} + \beta_1^{(k)} \cdot \text{Nutrient}_i$$

where k in {Short, Long} and Nutrient_i is the nutrient density (per 1,000 kcal) for the ith nutrient.

#### Model 2: Demographics-Adjusted
$$\log\left(\frac{P(Y = k)}{P(Y = \text{Recommended})}\right) = \beta_0^{(k)} + \beta_1^{(k)} \cdot \text{Nutrient}_i + \beta_2^{(k)} \cdot \text{Age} + \beta_3^{(k)} \cdot \text{Sex} + \boldsymbol{\beta}_4^{(k)} \cdot \text{Race/Ethnicity} + \boldsymbol{\beta}_5^{(k)} \cdot \text{Education} + \beta_6^{(k)} \cdot \text{Income-to-Poverty Ratio} + \beta_7^{(k)} \cdot \text{Total Energy}$$

Note: Total energy intake (DR1TKCAL) is included as a covariate in all adjusted models to control for residual confounding by overall dietary quantity beyond what is captured by nutrient density standardization (residual method).

#### Model 3: Fully Adjusted (Primary Model)
$$\log\left(\frac{P(Y = k)}{P(Y = \text{Recommended})}\right) = \beta_0^{(k)} + \beta_1^{(k)} \cdot \text{Nutrient}_i + \beta_2^{(k)} \cdot \text{Age} + \beta_3^{(k)} \cdot \text{Sex} + \boldsymbol{\beta}_4^{(k)} \cdot \text{Race/Ethnicity} + \boldsymbol{\beta}_5^{(k)} \cdot \text{Education} + \beta_6^{(k)} \cdot \text{Income-to-Poverty Ratio} + \beta_7^{(k)} \cdot \text{Total Energy} + \beta_8^{(k)} \cdot \text{BMI}$$

**Results reporting:** For each nutrient and model, we report the odds ratio (OR) with 95% confidence interval (CI) and p-value for both Short vs. Recommended and Long vs. Recommended comparisons. Odds ratios represent the change in odds of being in the Short or Long sleep category (relative to Recommended) per 1 standard deviation (SD) increase in nutrient density to facilitate comparability across nutrients with different units. The per-SD scaling is computed from the survey-weighted standard deviation of each nutrient density variable.

### 5.4 Subgroup Analyses

To assess potential effect modification, stratified analyses are conducted for the fully adjusted model (Model 3) by:

1. **Sex:** Males vs. Females
2. **Race/Ethnicity:** Non-Hispanic White, Non-Hispanic Black, Hispanic (Mexican American + Other Hispanic), Non-Hispanic Asian, Other/Multi-Racial

Effect modification is formally tested by including multiplicative interaction terms (nutrient x modifier) in the fully adjusted model and evaluating the joint significance of interaction terms using an adjusted Wald test:

$$\log\left(\frac{P(Y = k)}{P(Y = \text{Recommended})}\right) = \text{Model 3} + \beta_{\text{int}}^{(k)} \cdot (\text{Nutrient}_i \times \text{Modifier})$$

A significance threshold of p < 0.10 (two-sided) is used for interaction terms to maintain sensitivity for detecting effect modification, given the typically lower statistical power for interaction tests. Stratified results are reported regardless of interaction significance for descriptive purposes.

### 5.5 Multiple Comparisons

Given the examination of 15 nutrients across multiple models, the risk of Type I error due to multiple comparisons is addressed using the Benjamini-Hochberg False Discovery Rate (FDR) procedure with a target FDR of 5%. The FDR correction is applied separately within each model tier (Model 1, Model 2, Model 3) and within each outcome comparison (Short vs. Recommended, Long vs. Recommended). Both unadjusted p-values and FDR-adjusted q-values are reported. Statistical significance for individual nutrient associations is declared at q < 0.05 after FDR adjustment.

---

## 6. Outlier Handling and Data Cleaning

### 6.1 Continuous Variable Outlier Screening

All continuous variables (nutrient intakes, nutrient densities, age, BMI, income-to-poverty ratio) are screened for extreme outliers prior to inclusion in statistical models. The outlier screening procedure is:

1. **Compute z-scores** for each continuous variable using the survey-weighted mean and standard deviation:
   $$z_i = \frac{x_i - \bar{x}_w}{s_w}$$
   where $\bar{x}_w$ and $s_w$ are the survey-weighted mean and standard deviation, respectively.

2. **Flag and remove observations** where |z| > 4 for any continuous variable. This threshold corresponds to approximately 0.006% of a normal distribution in each tail, capturing only extreme outliers while preserving the majority of legitimate data points.

3. **Document exclusion counts** for each variable contributing to outlier removal. These counts are reported in the STROBE flow diagram and in a supplementary table.

4. **Perform outlier removal iteratively**: after initial removal, z-scores are recomputed on the reduced sample. If additional observations exceed |z| > 4 on the recalculated distribution, they are also removed. Iteration continues until no further outliers are identified (convergence).

### 6.2 Implausible Energy Intake Exclusion

Extreme energy intakes are excluded prior to outlier screening as a separate data quality step:
- **Females:** DR1TKCAL < 500 kcal/day or DR1TKCAL > 5,000 kcal/day
- **Males:** DR1TKCAL < 500 kcal/day or DR1TKCAL > 8,000 kcal/day

These sex-specific thresholds follow standard NHANES dietary analysis conventions (e.g., Moshfegh et al., 2008; Ahluwalia et al., 2016) and are applied before the |z| > 4 outlier rule.

### 6.3 Categorical Variable Level Exclusion

For categorical covariates, levels with < 5% of the unweighted sample are evaluated for exclusion or collapsing:

- **Race/ethnicity:** If the "Other/Multi-Racial" category (RIDRETH3 = 7) comprises < 5% of the analytic sample, it will be collapsed with the nearest substantively appropriate group or excluded. Given NHANES oversampling, all other race/ethnicity categories are expected to exceed the 5% threshold.
- **Education:** If "Less than 9th grade" (DMDEDUC2 = 1) falls below 5%, it will be combined with "9-11th grade" (DMDEDUC2 = 2) to form a "Less than high school" category.

The 5% threshold is evaluated on the unweighted analytic sample. All collapsing decisions are documented and reported.

---

## 7. Missing Data

### 7.1 Missing Data Assessment

The extent and pattern of missing data are assessed for all analysis variables. The percentage of missing observations is computed for each variable and reported in a supplementary table. Little's MCAR (Missing Completely At Random) test is conducted to evaluate whether the missing data pattern is consistent with MCAR.

### 7.2 Primary Approach: Complete Case Analysis

The primary analysis uses complete case (listwise deletion) analysis, restricting to participants with non-missing values on all outcome, exposure, and covariate variables. This is standard practice in NHANES analyses where survey weights already partially account for non-response. The analytic sample size after listwise deletion is reported in the STROBE flow diagram.

### 7.3 Sensitivity: Multiple Imputation

If more than 5% of the analytic sample has missing data on covariates (particularly INDFMPIR and BMXBMI, which are common sources of missingness in NHANES), a sensitivity analysis using multiple imputation (MI) will be performed. The MI procedure will:

- Generate M = 20 imputed datasets using chained equations (predictive mean matching for continuous variables, logistic regression for binary variables, multinomial regression for multi-category variables)
- Include auxiliary variables (additional demographic and health variables predictive of missingness) in the imputation model
- Apply survey-weighted analyses to each imputed dataset and combine estimates using Rubin's rules

Results from complete case and MI analyses will be compared for consistency.

---

## 8. Sensitivity Analyses

Multiple sensitivity analyses are planned to assess the robustness of the primary findings:

### 8.1 Alternative Sleep Outcome Definitions

1. **Binary sleep outcome:** Short sleep (< 7 hours) vs. Adequate sleep (>= 7 hours). Survey-weighted binary logistic regression replaces multinomial logistic regression. This simplification improves statistical power and facilitates comparison with prior studies using a dichotomous sleep outcome.

2. **Alternative cutpoints:** 
   - Short (< 6 hours) vs. Recommended (6-8 hours) vs. Long (> 8 hours) — using a more conservative short sleep definition
   - Continuous sleep duration as the outcome in survey-weighted linear regression — to assess dose-response relationships without categorization

### 8.2 Alternative Weight Selection

Repeat the primary analysis using the Day 1 dietary weight (WTDRD1/3) instead of the MEC examination weight (WTMEC2YR/3) to evaluate sensitivity to weight selection.

### 8.3 Alternative Nutrient Modeling

1. **Nutrient quartiles:** Each nutrient density variable is categorized into survey-weighted quartiles (Q1-Q4), with Q1 as the reference. This approach relaxes the linearity assumption and facilitates interpretation. Tests for linear trend across quartiles are conducted by modeling the quartile median as a continuous variable.

2. **Absolute nutrient intakes:** Repeat the primary analysis using absolute (non-density-standardized) nutrient intakes with total energy intake as a covariate (standard multivariate method) to compare with the nutrient density approach.

3. **Mutual adjustment:** A model including all nutrients simultaneously (with VIF monitoring) to assess which nutrients maintain significance after mutual adjustment.

### 8.4 BMI as Mediator vs. Confounder

Given that BMI may be on the causal pathway between diet and sleep (i.e., a mediator rather than a confounder), we compare Model 2 (without BMI) and Model 3 (with BMI). If estimates change substantially (> 10% change in ORs), this suggests potential mediation, and the causal interpretation is discussed accordingly.

### 8.5 Exclusion of Diagnosed Sleep Disorders

Repeat the primary analysis after excluding participants who report a diagnosed sleep disorder (SLQ060 == 1) to assess whether associations are driven by clinical sleep pathology.

### 8.6 Weekend vs. Weekday Dietary Recall

Examine whether associations differ by the day of dietary recall (weekday vs. weekend) using interaction terms. Weekend dietary patterns may differ systematically from weekday patterns.

---

## 9. Software and Implementation

All analyses are conducted in Python 3.x within a secure, network-isolated Docker container (`nhanes-analysis-vault`) to ensure participant data confidentiality. The container mounts NHANES data as read-only and outputs only aggregated results.

### 9.1 Key Python Packages

| Package | Version | Purpose |
|---|---|---|
| pandas | >= 1.5 | Data management and manipulation |
| numpy | >= 1.23 | Numerical computations |
| statsmodels | >= 0.14 | Survey-weighted regression (GLM, multinomial logit) |
| scipy | >= 1.10 | Statistical tests, z-score computation |
| matplotlib | >= 3.7 | Figures and visualizations |
| seaborn | >= 0.12 | Statistical visualization (heatmaps, forest plots) |

### 9.2 Survey Design Implementation

The complex survey design is implemented using `statsmodels` with Taylor series linearization for variance estimation. Survey-weighted regression models are fit using generalized linear models with appropriate link functions and covariance estimation accounting for clustering and stratification. Specifically:

- Survey-weighted means and proportions: computed using weighted statistics with linearized standard errors
- Multinomial logistic regression: implemented via separate survey-weighted binary logistic regressions (Short vs. Recommended, Long vs. Recommended) using `statsmodels.genmod.generalized_linear_model.GLM` with a logit link and survey-weighted design matrices, or via `statsmodels.discrete.discrete_model.MNLogit` if survey weight support is available
- Confidence intervals: Wald-type 95% CIs based on survey-adjusted standard errors
- All standard errors and test statistics are design-based (accounting for SDMVPSU and SDMVSTRA)

### 9.3 Reproducibility

- All random seeds are set explicitly for reproducibility of any stochastic procedures (e.g., multiple imputation)
- Analysis scripts are version-controlled and stored in `04-analysis/scripts/`
- Output tables and figures are generated programmatically and saved to `04-analysis/outputs/`
- A metadata log records the date, software versions, and parameters for each analysis run

---

## 10. Power and Sample Size Considerations

No formal a priori power analysis is conducted, as this is a secondary analysis of existing survey data. However, the expected analytic sample size provides strong statistical power:

- The combined NHANES 2013-2018 dataset includes approximately 29,400 MEC-examined participants, of whom roughly 16,000-17,000 are adults aged 20+ with complete dietary and sleep data after applying all exclusion criteria.
- With an expected outcome distribution of approximately 30-35% Short sleep, 55-60% Recommended sleep, and 5-10% Long sleep, and 15 exposures tested individually, the analytic sample provides sufficient power (> 80%) to detect odds ratios of 1.10-1.15 per SD increase in nutrient density at alpha = 0.05 (based on published power calculations for multinomial logistic regression with survey data of this magnitude).
- The Long sleep category will have the smallest sample size (~800-1,500 participants), which may limit power for detecting small effects in this group. This limitation is acknowledged.

---

## 11. Reporting Standards

### 11.1 STROBE Compliance

This study adheres to the Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) guidelines for cross-sectional studies. A completed STROBE checklist is included as a supplementary document.

### 11.2 Statistical Significance

- Two-sided p-values are reported throughout
- Statistical significance is defined at alpha = 0.05 for primary analyses
- FDR-adjusted q-values at q < 0.05 are used for multiple comparison correction
- Interaction terms are evaluated at alpha = 0.10
- Effect estimates are presented as odds ratios (ORs) with 95% confidence intervals
- All estimates are survey-weighted to produce nationally representative inferences

### 11.3 Table and Figure Plan

| Output | Content |
|---|---|
| Table 1 | Weighted descriptive statistics by sleep duration category |
| Table 2 | Survey-weighted multinomial logistic regression results (Models 1-3) for Short vs. Recommended sleep |
| Table 3 | Survey-weighted multinomial logistic regression results (Models 1-3) for Long vs. Recommended sleep |
| Table 4 | Subgroup analyses by sex (fully adjusted model) |
| Table 5 | Subgroup analyses by race/ethnicity (fully adjusted model) |
| Figure 1 | STROBE participant flow diagram |
| Figure 2 | Forest plot of adjusted ORs (Model 3) for all nutrients, Short vs. Recommended |
| Figure 3 | Forest plot of adjusted ORs (Model 3) for all nutrients, Long vs. Recommended |
| Figure 4 | Nutrient correlation heatmap |
| Figure 5 | Dose-response curves (predicted probabilities) for top significant nutrients by sleep category |
| Supplementary Table S1 | Missing data summary for all variables |
| Supplementary Table S2 | Outlier removal counts by variable |
| Supplementary Table S3 | Sensitivity analysis results (binary outcome, alternative cutpoints) |
| Supplementary Table S4 | VIF diagnostics for collinearity assessment |
| Supplementary Table S5 | Results using WTDRD1/3 dietary weights |

---

## 12. Ethical Considerations

NHANES protocols are reviewed and approved by the NCHS Research Ethics Review Board (ERB). All participants provided written informed consent. The data are publicly available in de-identified form. This secondary analysis uses only de-identified public-use data and does not require separate institutional review board (IRB) approval; however, all analyses are conducted in a secure, network-isolated environment to maintain data stewardship best practices.

---

## 13. Limitations

The following methodological limitations are acknowledged a priori:

1. **Cross-sectional design:** Temporal and causal relationships between dietary intake and sleep duration cannot be established. Reverse causation (poor sleep leading to altered dietary choices) cannot be excluded.

2. **Single 24-hour dietary recall:** Day 1 recall data represent a single day of intake and may not reflect habitual dietary patterns. Within-person variability is not captured. However, single-day recalls are valid for estimating population-level mean intakes.

3. **Self-reported sleep duration:** SLD010H captures usual weekday/workday sleep duration by self-report, which may be subject to recall bias and social desirability bias. Objective actigraphy data are not available for NHANES 2013-2018.

4. **Residual confounding:** Despite adjustment for major sociodemographic and anthropometric confounders, unmeasured confounders (e.g., physical activity, alcohol use, mental health conditions, shift work, medications, sleep environment) may bias estimates.

5. **Top-coding of age:** Age is top-coded at 80 years in NHANES, which may attenuate associations in the oldest age group.

6. **Nutrient density limitations:** Standardizing per 1,000 kcal may not fully account for the complexities of overall dietary patterns. Residual confounding by diet quality is possible.

---

## References for Methods

- Centers for Disease Control and Prevention (CDC). National Health and Nutrition Examination Survey: Analytic Guidelines, 2011-2014 and 2015-2016. https://wwwn.cdc.gov/nchs/nhanes/analyticguidelines.aspx
- Hirshkowitz M, Whiton K, Albert SM, et al. National Sleep Foundation's sleep time duration recommendations: methodology and results summary. Sleep Health. 2015;1(1):40-43.
- Watson NF, Badr MS, Belenky G, et al. Recommended amount of sleep for a healthy adult: a joint consensus statement. Sleep. 2015;38(6):843-844.
- Johnson CL, Paulose-Ram R, Ogden CL, et al. National Health and Nutrition Examination Survey: Analytic guidelines, 1999-2010. Vital Health Stat 2. 2013;(161):1-24.
- Moshfegh AJ, Rhodes DG, Baer DJ, et al. The US Department of Agriculture Automated Multiple-Pass Method reduces bias in the collection of energy intakes. Am J Clin Nutr. 2008;88(2):324-332.
- Lumley T. Analysis of complex survey samples. J Stat Softw. 2004;9(8):1-19.
- Benjamini Y, Hochberg Y. Controlling the false discovery rate: a practical and powerful approach to multiple testing. J R Stat Soc Series B. 1995;57(1):289-300.
- von Elm E, Altman DG, Egger M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement. Lancet. 2007;370(9596):1453-1457.
