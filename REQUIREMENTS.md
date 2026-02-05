# Data Requirements

## Primary Outcome
- Sleep duration (hours/night on weekdays): SLD010H from SLQ dataset
- Categorized as: Short (<7h), Recommended (7-9h), Long (>9h)

## Primary Exposures (Dietary Nutrients from DR1TOT)
- Total energy intake (kcal): DR1TKCAL
- Protein (g): DR1TPROT
- Carbohydrates (g): DR1TCARB
- Total sugars (g): DR1TSUGR
- Dietary fiber (g): DR1TFIBE
- Total fat (g): DR1TTFAT
- Saturated fat (g): DR1TSFAT
- Caffeine (mg): DR1TCAFF
- Vitamin D (mcg): DR1TVD
- Magnesium (mg): DR1TMAGN
- Vitamin B6 (mg): DR1TVB6
- Vitamin B12 (mcg): DR1TVB12
- Iron (mg): DR1TIRON
- Calcium (mg): DR1TCALC
- Zinc (mg): DR1TZINC

## Covariates (from DEMO and BMX)
- Age (years): RIDAGEYR
- Sex: RIAGENDR
- Race/ethnicity: RIDRETH3
- Education: DMDEDUC2
- Family income-to-poverty ratio: INDFMPIR
- BMI: BMXBMI
- Survey weights: WTMEC2YR (adjusted for 3-cycle pooling = WTMEC2YR / 3)
- Cluster: SDMVPSU
- Strata: SDMVSTRA

## Inclusion/Exclusion Criteria
- Include: Adults aged 20+ years
- Include: Complete and reliable Day 1 dietary recall (DR1DRSTZ == 1)
- Include: Valid sleep duration data (2-11 hours, excluding 77/99)
- Exclude: Pregnant women
- Exclude: Extreme energy intakes (<500 or >5000 kcal/day for women; <500 or >8000 kcal/day for men)

## NHANES Cycles
- H = 2013-2014
- I = 2015-2016
- J = 2017-2018
