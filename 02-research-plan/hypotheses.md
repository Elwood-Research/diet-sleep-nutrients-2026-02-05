# Hypotheses: Dietary Nutrient Intake and Sleep Duration

**Study:** diet-sleep-nutrients-2026-02-05  
**Date:** 2026-02-05

---

## Primary Hypotheses

### H1: Caffeine Intake and Short Sleep Duration

**Statement:** Higher dietary caffeine intake (mg/day) is associated with significantly increased odds of short sleep (<7 hours/night) relative to recommended sleep (7-9 hours/night), after adjustment for age, sex, race/ethnicity, education, income-to-poverty ratio, BMI, and total energy intake.

**Direction:** Positive association (higher caffeine -> higher odds of short sleep)

**Exposure variable:** DR1TCAFF (Caffeine, mg)  
**Outcome:** SLD010H categorized as short (<7h) vs. recommended (7-9h, reference)

**Rationale:** Caffeine is an adenosine A1 and A2A receptor antagonist that promotes wakefulness, delays sleep onset, and reduces total sleep time in a dose-dependent manner. A comprehensive systematic review by Clark and Landolt (2017) confirmed consistent reductions in total sleep time and sleep efficiency across both epidemiological and experimental studies. Earlier population-based evidence from Sanchez-Ortuno et al. (2005) showed that heavy caffeine consumers slept approximately 30 minutes less per night than light consumers. In the NHANES dietary recall, caffeine represents total intake from food and beverages on the recall day.

**Expected effect size:** OR approximately 1.10-1.25 per 100 mg/day increase in caffeine intake for short sleep vs. recommended sleep.

**Statistical test:** Survey-weighted multinomial logistic regression, Model 3 (fully adjusted). Report OR with 95% CI.

---

### H2: Dietary Fiber Intake and Recommended Sleep Duration

**Statement:** Higher dietary fiber intake (g/day) is associated with significantly increased odds of recommended sleep (7-9 hours/night) relative to short sleep (<7 hours), after adjustment for covariates.

**Direction:** Protective association (higher fiber -> lower odds of short sleep, equivalently higher odds of recommended sleep)

**Exposure variable:** DR1TFIBE (Dietary Fiber, g)  
**Outcome:** SLD010H categorized as recommended (7-9h) vs. short (<7h)

**Rationale:** The landmark controlled feeding study by St-Onge et al. (2016) demonstrated that greater fiber intake predicted significantly more slow-wave (deep) sleep. In a large NHANES analysis (n=14,360, cycles 2009-2014), Chen et al. (2024) found a significant inverse association between dietary fiber intake and sleep disorders, with an OR of 0.76 for the highest vs. lowest quartile. The protective effect was particularly pronounced in women and individuals with BMI > 30. Fiber-rich diets are also markers of overall diet quality, which has been linked to better sleep health.

**Expected effect size:** OR approximately 0.85-0.95 per 5 g/day increase in fiber intake for short sleep vs. recommended sleep.

**Statistical test:** Survey-weighted multinomial logistic regression, Model 3. Report OR with 95% CI.

---

### H3: Magnesium and Vitamin D Intake and Recommended Sleep Duration

**Statement:** Higher dietary magnesium (mg/day) and vitamin D (mcg/day) intakes are independently associated with increased odds of recommended sleep (7-9 hours/night) relative to short sleep (<7 hours), after adjustment for covariates.

**Direction:** Protective association for both nutrients (higher intake -> lower odds of short sleep)

**Exposure variables:** DR1TMAGN (Magnesium, mg), DR1TVD (Vitamin D, mcg)  
**Outcome:** SLD010H categorized as recommended (7-9h) vs. short (<7h)

**Rationale:**  
- *Magnesium:* Zhao et al. (2025) analyzed NHANES 2009-2018 (n=21,840) and found that higher dietary magnesium was independently associated with normal sleep duration (OR=1.07). Magnesium acts as a natural NMDA receptor antagonist and GABA receptor agonist, promoting neuronal relaxation and supporting melatonin synthesis. A meta-analysis by Mah and Pitre (2021) found magnesium supplementation reduced sleep onset latency by approximately 17 minutes. Alsheikh et al. (2025) connected higher magnesium intake with 39% lower odds of circadian syndrome.
- *Vitamin D:* Vitamin D receptors are expressed in hypothalamic and brainstem regions involved in sleep regulation. Piovezan et al. (2017) found that short sleep was independently associated with vitamin D deficiency. The systematic review by Chan and Lo (2022) demonstrated that vitamin D supplementation improved subjective sleep quality (mean PSQI difference: -1.63). Ikonte et al. (2019) found vitamin D inadequacy in both male and female short sleepers across all age groups.

**Expected effect size:** Magnesium: OR approximately 0.92-0.97 per 50 mg/day increase. Vitamin D: OR approximately 0.90-0.96 per 2 mcg/day increase.

**Statistical test:** Survey-weighted multinomial logistic regression, Model 3. Separate models for each nutrient. Report ORs with 95% CIs.

---

### H4: Total Sugar Intake and U-Shaped Association with Sleep Duration

**Statement:** Higher total sugar intake (g/day) is associated with increased odds of both short sleep (<7 hours) and long sleep (>9 hours) relative to recommended sleep (7-9 hours), consistent with a U-shaped (or J-shaped) dose-response relationship.

**Direction:** Dual-direction (higher sugar -> increased odds of both short AND long sleep)

**Exposure variable:** DR1TSUGR (Total Sugars, g)  
**Outcome:** SLD010H categorized as short (<7h) AND long (>9h) vs. recommended (7-9h, reference)

**Rationale:** Tian et al. (2025) analyzed 15,871 hypertensive NHANES participants and identified U-shaped associations between sugar intake and sleep disorders, with an inflection point at approximately 140g sugar/day. St-Onge et al. (2016) demonstrated experimentally that higher sugar intake was associated with more frequent nighttime arousals. Excess sugar intake may promote sleep disruption through systemic inflammation (elevated IL-6, TNF-alpha, CRP) and glycemic instability, while very low sugar intake may reflect restrictive dietary patterns associated with stress or disordered eating that also impair sleep. The U-shaped pattern suggests that both extremes of sugar consumption are detrimental to sleep.

**Expected effect size:** Elevated ORs in both the lowest and highest quartiles of sugar intake compared to the middle quartiles, for both short and long sleep.

**Statistical test:** Survey-weighted multinomial logistic regression with restricted cubic splines (3-4 knots). Likelihood ratio test comparing spline model to linear model (test for nonlinearity). Visual inspection of dose-response curves.

---

### H5: Effect Modification by Sex and Race/Ethnicity

**Statement:** The associations between dietary nutrient intake and sleep duration differ significantly by (a) sex and (b) race/ethnicity. Specifically:
- (a) Women will show stronger associations between micronutrient inadequacy (especially magnesium, vitamin D, calcium) and short sleep compared to men.
- (b) Non-Hispanic Black adults will show a stronger caffeine-short sleep association compared to Non-Hispanic White adults.

**Direction:** Interaction effects (heterogeneous associations across subgroups)

**Modifier variables:** RIAGENDR (Sex: 1=Male, 2=Female), RIDRETH3 (Race/Ethnicity)  
**Exposure variables:** All nutrient variables (focus on DR1TMAGN, DR1TVD, DR1TCALC for sex modification; DR1TCAFF for race/ethnicity modification)  
**Outcome:** SLD010H categorized as short, recommended, long

**Rationale:**  
- *Sex:* Ikonte et al. (2019) demonstrated a striking gender disparity: women with short sleep had inadequate intake of seven nutrients (calcium, magnesium, vitamins A, C, D, E, and K), while men with short sleep only showed inadequacy for vitamin D. This suggests that female-specific physiological factors (hormonal fluctuations, higher nutrient requirements during reproductive years) may amplify the nutrient-sleep relationship.
- *Race/ethnicity:* Whinnery et al. (2014) documented that Non-Hispanic Black adults have the highest prevalence of short sleep. Feinstein et al. (2020) confirmed persistent racial/ethnic disparities in sleep duration and disturbances, particularly among Black women. These disparities may interact with dietary patterns, as diet quality also varies systematically by race/ethnicity and socioeconomic position.

**Statistical test:** Multiplicative interaction terms (nutrient x sex, nutrient x race/ethnicity) in the fully adjusted multinomial logistic regression. Report interaction p-values. Conduct stratified analyses when interaction p < 0.10. Apply Bonferroni correction within each modifier category.

---

## Secondary Hypotheses

### H6: Total Energy Intake and Short Sleep Duration

**Statement:** Higher total daily energy intake (kcal/day) is associated with increased odds of short sleep (<7 hours/night) relative to recommended sleep, independent of BMI and demographic covariates.

**Direction:** Positive association (higher energy -> higher odds of short sleep)

**Exposure variable:** DR1TKCAL (Total Energy, kcal)  
**Outcome:** SLD010H categorized as short (<7h) vs. recommended (7-9h)

**Rationale:** Short sleep duration increases circulating ghrelin and decreases leptin, promoting hunger and increasing energy intake (Vujovic et al., 2022). Conversely, energy-dense diets high in processed foods promote inflammatory cascades and metabolic disruption that may impair sleep architecture. Grandner et al. (2013) found that very short sleepers (<5h) had lower caloric intake, but short sleepers (5-6h) had variable patterns, suggesting a nonlinear relationship.

**Expected effect size:** OR approximately 1.02-1.08 per 250 kcal/day increase.

---

### H7: Saturated Fat Intake and Short Sleep Duration

**Statement:** Higher saturated fat intake (g/day) is associated with increased odds of short sleep relative to recommended sleep, after controlling for total energy intake.

**Direction:** Positive association (higher saturated fat -> higher odds of short sleep)

**Exposure variable:** DR1TSFAT (Saturated Fat, g)  
**Outcome:** SLD010H categorized as short (<7h) vs. recommended (7-9h)

**Rationale:** St-Onge et al. (2016) provided direct experimental evidence that higher saturated fat intake was associated with less slow-wave (deep) sleep and more nighttime arousals. Saturated fat promotes systemic inflammation through activation of toll-like receptor 4 (TLR4) and NF-kB pathways, increasing pro-inflammatory cytokines (IL-6, TNF-alpha) that are known disruptors of sleep architecture. Tian et al. (2025) found positive associations between dietary fat intake and sleep disorders in NHANES hypertensive patients.

**Expected effect size:** OR approximately 1.05-1.15 per 10 g/day increase.

---

## Summary Table

| Hypothesis | Exposure | Expected Direction | Key Supporting Reference |
|---|---|---|---|
| H1 | Caffeine (mg) | + short sleep | Clark & Landolt, 2017 |
| H2 | Dietary Fiber (g) | - short sleep | St-Onge et al., 2016; Chen et al., 2024 |
| H3 | Magnesium (mg), Vitamin D (mcg) | - short sleep | Zhao et al., 2025; Chan & Lo, 2022 |
| H4 | Total Sugars (g) | U-shaped (+ short AND + long) | Tian et al., 2025; St-Onge et al., 2016 |
| H5 | Nutrient x Sex / Race interaction | Heterogeneous effects | Ikonte et al., 2019; Whinnery et al., 2014 |
| H6 | Total Energy (kcal) | + short sleep | Vujovic et al., 2022 |
| H7 | Saturated Fat (g) | + short sleep | St-Onge et al., 2016 |

---

## Alpha Level and Multiple Testing

- Primary significance level: alpha = 0.05 (two-sided)
- For interaction tests (H5): alpha = 0.10 as the threshold for conducting stratified analyses
- Bonferroni correction applied within families of tests:
  - Primary nutrients (H1-H4): 5 primary tests -> adjusted alpha = 0.01
  - Sex interactions: 15 nutrients x 1 modifier -> adjusted alpha = 0.003
  - Race/ethnicity interactions: 15 nutrients x 1 modifier -> adjusted alpha = 0.003
- False discovery rate (FDR) correction (Benjamini-Hochberg) will be applied as a sensitivity analysis for the full set of nutrient associations
