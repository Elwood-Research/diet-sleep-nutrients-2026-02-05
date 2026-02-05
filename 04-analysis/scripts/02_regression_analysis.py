#!/usr/bin/env python3
"""
Script 2: Primary Regression Analysis
======================================
Dietary Nutrient Intake and Sleep Duration: NHANES 2013-2018

Survey-weighted binary logistic regressions:
  - Short sleep (<7h) vs Recommended (7-9h)
  - Long sleep (>9h) vs Recommended (7-9h)
  
Three model tiers for each of 15 nutrients:
  Model 1: Unadjusted (nutrient only)
  Model 2: + demographics + total energy
  Model 3: + BMI (fully adjusted)

IMPORTANT: Uses normalized weights (sum to N) with robust/sandwich SE 
to avoid inflated precision from raw survey weights.
"""

import os
import sys
import warnings
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.genmod.generalized_linear_model import GLM
from statsmodels.genmod import families
from scipy import stats

warnings.filterwarnings('ignore')

# ─── Paths ────────────────────────────────────────────────────────────────────
STUDY_DIR = '/study'
SCRIPTS_DIR = os.path.join(STUDY_DIR, '04-analysis', 'scripts')
OUT_TABLES = os.path.join(STUDY_DIR, '04-analysis', 'outputs', 'tables')
os.makedirs(OUT_TABLES, exist_ok=True)

# ─── Load Analytic Data ──────────────────────────────────────────────────────
print("=" * 70)
print("SCRIPT 2: Primary Regression Analysis")
print("=" * 70)

print("\n[1/6] Loading analytic dataset...")
df = pd.read_csv(os.path.join(SCRIPTS_DIR, 'analytic_data.csv'))
print(f"  Analytic sample: N = {len(df):,}")

# ─── Variable Setup ──────────────────────────────────────────────────────────

NUTRIENTS = {
    'PROT_density': 'Protein',
    'CARB_density': 'Carbohydrates',
    'SUGR_density': 'Total Sugars',
    'FIBE_density': 'Dietary Fiber',
    'TFAT_density': 'Total Fat',
    'SFAT_density': 'Saturated Fat',
    'VD_density': 'Vitamin D',
    'MAGN_density': 'Magnesium',
    'VB6_density': 'Vitamin B6',
    'VB12_density': 'Vitamin B12',
    'IRON_density': 'Iron',
    'CALC_density': 'Calcium',
    'ZINC_density': 'Zinc',
    'DR1TCAFF': 'Caffeine',
    'DR1TKCAL': 'Total Energy',
}

# ─── Create Dummy Variables ──────────────────────────────────────────────────
print("\n[2/6] Preparing covariates...")

df['sex_male'] = (df['RIAGENDR'] == 1).astype(int)

race_cats = sorted(df['RIDRETH3'].unique())
ref_race = 3
race_dummies = []
for rc in race_cats:
    if rc == ref_race:
        continue
    col = f'race_{int(rc)}'
    df[col] = (df['RIDRETH3'] == rc).astype(int)
    race_dummies.append(col)

educ_cats = sorted(df['DMDEDUC2'].unique())
ref_educ = 5
educ_dummies = []
for ec in educ_cats:
    if ec == ref_educ:
        continue
    col = f'educ_{int(ec)}'
    df[col] = (df['DMDEDUC2'] == ec).astype(int)
    educ_dummies.append(col)

# ─── Standardize Nutrients per Weighted SD ────────────────────────────────────
print("\n[3/6] Standardizing nutrient variables (per weighted SD)...")

nutrient_stats = {}
for nvar in NUTRIENTS.keys():
    w = df['WTMEC6YR'].values
    x = df[nvar].values
    wmean = np.average(x, weights=w)
    wvar = np.average((x - wmean)**2, weights=w)
    wsd = np.sqrt(wvar)
    nutrient_stats[nvar] = {'mean': wmean, 'sd': wsd}
    df[f'{nvar}_z'] = (x - wmean) / wsd if wsd > 0 else 0
    print(f"  {NUTRIENTS[nvar]}: weighted mean = {wmean:.2f}, weighted SD = {wsd:.2f}")

# ─── Define Model Covariates ─────────────────────────────────────────────────

model2_covariates = ['RIDAGEYR', 'sex_male'] + race_dummies + educ_dummies + ['INDFMPIR']
model3_covariates = model2_covariates + ['BMXBMI']

# ─── Regression Function with proper weight handling ──────────────────────────

def run_weighted_logistic(df_sub, outcome_col, exposure_z, covariates, weight_col='WTMEC6YR'):
    """
    Run survey-weighted binary logistic regression.
    
    Uses normalized weights (sum to N) with robust (sandwich/HC1) standard errors.
    This approach preserves the relative weighting structure while ensuring
    the effective sample size matches the actual N, avoiding spuriously
    narrow confidence intervals.
    """
    y = df_sub[outcome_col].values
    X_cols = [exposure_z] + covariates
    X = df_sub[X_cols].values
    X = sm.add_constant(X)
    w_raw = df_sub[weight_col].values
    
    # Normalize weights to sum to N (preserve relative structure)
    n = len(y)
    w_norm = w_raw / w_raw.sum() * n
    
    try:
        model = GLM(y, X, family=families.Binomial(), freq_weights=w_norm)
        # Use robust (sandwich/HC1) covariance for proper SEs
        result = model.fit(maxiter=100, method='IRLS', cov_type='HC1')
        
        beta = result.params[1]
        se = result.bse[1]
        p_val = result.pvalues[1]
        
        or_val = np.exp(beta)
        ci_lower = np.exp(beta - 1.96 * se)
        ci_upper = np.exp(beta + 1.96 * se)
        
        return {
            'OR': or_val,
            'CI_lower': ci_lower,
            'CI_upper': ci_upper,
            'p_value': p_val,
            'beta': beta,
            'se': se,
            'n': n,
            'converged': True,
        }
    except Exception as e:
        return {
            'OR': np.nan,
            'CI_lower': np.nan,
            'CI_upper': np.nan,
            'p_value': np.nan,
            'beta': np.nan,
            'se': np.nan,
            'n': n,
            'converged': False,
            'error': str(e),
        }

# ─── FDR Correction ──────────────────────────────────────────────────────────

def benjamini_hochberg(p_values):
    """Apply Benjamini-Hochberg FDR correction."""
    p_arr = np.array(p_values, dtype=float)
    n = len(p_arr)
    if n == 0:
        return []
    
    valid = ~np.isnan(p_arr)
    q_values = np.full(n, np.nan)
    
    if valid.sum() == 0:
        return q_values.tolist()
    
    valid_p = p_arr[valid]
    sorted_idx = np.argsort(valid_p)
    sorted_p = valid_p[sorted_idx]
    
    m = len(sorted_p)
    q_sorted = np.zeros(m)
    q_sorted[-1] = min(sorted_p[-1], 1.0)
    
    for i in range(m - 2, -1, -1):
        q_sorted[i] = min(sorted_p[i] * m / (i + 1), q_sorted[i + 1])
    
    unsorted_q = np.zeros(m)
    unsorted_q[sorted_idx] = q_sorted
    
    q_values[valid] = unsorted_q
    return q_values.tolist()

# ─── Run Regressions ─────────────────────────────────────────────────────────
print("\n[4/6] Running regression models...")

df_short_rec = df[df['sleep_cat'].isin(['Short (<7h)', 'Recommended (7-9h)'])].copy()
df_short_rec['outcome'] = (df_short_rec['sleep_cat'] == 'Short (<7h)').astype(int)

df_long_rec = df[df['sleep_cat'].isin(['Long (>9h)', 'Recommended (7-9h)'])].copy()
df_long_rec['outcome'] = (df_long_rec['sleep_cat'] == 'Long (>9h)').astype(int)

print(f"  Short vs Recommended: N = {len(df_short_rec):,} (Short: {df_short_rec['outcome'].sum():,})")
print(f"  Long vs Recommended: N = {len(df_long_rec):,} (Long: {df_long_rec['outcome'].sum():,})")

results_all = []

for nvar, nlabel in NUTRIENTS.items():
    exposure_z = f'{nvar}_z'
    
    if nvar == 'DR1TKCAL':
        m2_covs = model2_covariates.copy()
        m3_covs = model3_covariates.copy()
    else:
        m2_covs = model2_covariates + ['DR1TKCAL']
        m3_covs = model3_covariates + ['DR1TKCAL']
    
    for model_num, covariates in [(1, []), (2, m2_covs), (3, m3_covs)]:
        model_name = f'Model {model_num}'
        
        res_short = run_weighted_logistic(df_short_rec, 'outcome', exposure_z, covariates)
        results_all.append({
            'Nutrient': nlabel,
            'Nutrient_var': nvar,
            'Comparison': 'Short vs Recommended',
            'Model': model_name,
            **res_short,
        })
        
        res_long = run_weighted_logistic(df_long_rec, 'outcome', exposure_z, covariates)
        results_all.append({
            'Nutrient': nlabel,
            'Nutrient_var': nvar,
            'Comparison': 'Long vs Recommended',
            'Model': model_name,
            **res_long,
        })
    
    print(f"  Completed: {nlabel}")

results_df = pd.DataFrame(results_all)

# ─── Apply FDR Correction ────────────────────────────────────────────────────
print("\n[5/6] Applying FDR correction...")

results_df['q_value'] = np.nan
for model_name in ['Model 1', 'Model 2', 'Model 3']:
    for comp in ['Short vs Recommended', 'Long vs Recommended']:
        mask = (results_df['Model'] == model_name) & (results_df['Comparison'] == comp)
        p_vals = results_df.loc[mask, 'p_value'].values
        q_vals = benjamini_hochberg(p_vals)
        results_df.loc[mask, 'q_value'] = q_vals

results_df.to_csv(os.path.join(OUT_TABLES, 'regression_results_all.csv'), index=False)

# ─── Generate LaTeX Tables ───────────────────────────────────────────────────
print("\n[6/6] Generating LaTeX tables...")

def format_or_ci(row):
    if pd.isna(row['OR']):
        return '---'
    return f"{row['OR']:.2f} ({row['CI_lower']:.2f}--{row['CI_upper']:.2f})"

def format_p(p):
    if pd.isna(p):
        return '---'
    if p < 0.001:
        return '$<$0.001'
    return f"{p:.3f}"

def format_sig(q):
    if pd.isna(q):
        return ''
    if q < 0.001:
        return '$^{***}$'
    if q < 0.01:
        return '$^{**}$'
    if q < 0.05:
        return '$^{*}$'
    return ''

for comp, table_num, caption_comp in [
    ('Short vs Recommended', 2, 'Short Sleep ($<$7h) vs. Recommended (7--9h)'),
    ('Long vs Recommended', 3, 'Long Sleep ($>$9h) vs. Recommended (7--9h)'),
]:
    comp_df = results_df[results_df['Comparison'] == comp].copy()
    
    latex = []
    latex.append(r'\begin{table}[htbp]')
    latex.append(r'\centering')
    latex.append(r'\caption{Survey-Weighted Logistic Regression: ' + caption_comp + ', NHANES 2013--2018}')
    latex.append(r'\label{tab:table' + str(table_num) + '}')
    latex.append(r'\resizebox{\textwidth}{!}{%')
    latex.append(r'\begin{tabular}{l ccc ccc ccc}')
    latex.append(r'\hline')
    latex.append(r' & \multicolumn{3}{c}{Model 1 (Unadjusted)} & \multicolumn{3}{c}{Model 2 (Demographics)} & \multicolumn{3}{c}{Model 3 (Fully Adjusted)} \\')
    latex.append(r'\cmidrule(lr){2-4} \cmidrule(lr){5-7} \cmidrule(lr){8-10}')
    latex.append(r'Nutrient (per SD) & OR (95\% CI) & $p$ & $q$ & OR (95\% CI) & $p$ & $q$ & OR (95\% CI) & $p$ & $q$ \\')
    latex.append(r'\hline')
    
    for nvar, nlabel in NUTRIENTS.items():
        row_data = []
        row_data.append(nlabel.replace('&', r'\&'))
        
        for model_name in ['Model 1', 'Model 2', 'Model 3']:
            mask = (comp_df['Nutrient_var'] == nvar) & (comp_df['Model'] == model_name)
            if mask.sum() > 0:
                r = comp_df[mask].iloc[0]
                if not pd.isna(r['OR']):
                    or_ci = format_or_ci(r)
                    sig = format_sig(r['q_value'])
                    p_str = format_p(r['p_value'])
                    q_str = format_p(r['q_value'])
                    row_data.extend([f"{or_ci}{sig}", p_str, q_str])
                else:
                    row_data.extend(['---', '---', '---'])
            else:
                row_data.extend(['---', '---', '---'])
        
        latex.append(' & '.join(row_data) + r' \\')
    
    latex.append(r'\hline')
    latex.append(r'\multicolumn{10}{l}{\footnotesize OR = odds ratio; CI = confidence interval; $p$ = unadjusted $p$-value; $q$ = FDR-adjusted $q$-value.} \\')
    latex.append(r'\multicolumn{10}{l}{\footnotesize $^{*}q < 0.05$; $^{**}q < 0.01$; $^{***}q < 0.001$. Nutrients standardized per 1 SD increase (weighted).} \\')
    latex.append(r'\multicolumn{10}{l}{\footnotesize Model 1: unadjusted. Model 2: + age, sex, race/ethnicity, education, income-to-poverty ratio, total energy.} \\')
    latex.append(r'\multicolumn{10}{l}{\footnotesize Model 3: Model 2 + BMI. Survey weights normalized to N, robust (sandwich) SEs.} \\')
    latex.append(r'\end{tabular}')
    latex.append(r'}')
    latex.append(r'\end{table}')
    
    fname = f'table{table_num}_{"short" if table_num == 2 else "long"}_sleep_regression.tex'
    with open(os.path.join(OUT_TABLES, fname), 'w') as f:
        f.write('\n'.join(latex))
    print(f"  Saved: {fname}")

# ─── VIF Diagnostics ─────────────────────────────────────────────────────────
print("\n  Computing VIF diagnostics...")
from statsmodels.stats.outliers_influence import variance_inflation_factor

vif_cols = ['PROT_density_z'] + model3_covariates + ['DR1TKCAL']
X_vif = df[vif_cols].copy()
X_vif = sm.add_constant(X_vif)

vif_label_map = {
    'PROT_density_z': 'Protein Density (z-scored)',
    'RIDAGEYR': 'Age (years)',
    'sex_male': 'Sex (Male)',
    'INDFMPIR': 'Income-to-Poverty Ratio',
    'BMXBMI': 'Body Mass Index',
    'DR1TKCAL': 'Total Energy (kcal)',
}
race_label_map = {1: 'Mexican American', 2: 'Other Hispanic', 4: 'Non-Hispanic Black', 6: 'Non-Hispanic Asian', 7: 'Other/Multi-Racial'}
for rc in race_dummies:
    rcode = int(rc.split('_')[1])
    vif_label_map[rc] = f'Race: {race_label_map.get(rcode, rc)}'
educ_label_map_full = {3: 'High School/GED', 4: 'Some College/AA', 12: 'Less than High School'}
for ec in educ_dummies:
    ecode = int(ec.split('_')[1])
    vif_label_map[ec] = f'Education: {educ_label_map_full.get(ecode, ec)}'

vif_data = []
for i, col in enumerate(X_vif.columns):
    if col == 'const':
        continue
    try:
        vif_val = variance_inflation_factor(X_vif.values, i)
    except:
        vif_val = np.nan
    readable = vif_label_map.get(col, col)
    vif_data.append({'Variable': readable, 'VIF': vif_val})

vif_df = pd.DataFrame(vif_data)

latex_vif = []
latex_vif.append(r'\begin{table}[htbp]')
latex_vif.append(r'\centering')
latex_vif.append(r'\caption{Variance Inflation Factors (VIF) for Fully Adjusted Model Covariates}')
latex_vif.append(r'\label{tab:vif}')
latex_vif.append(r'\begin{tabular}{lr}')
latex_vif.append(r'\hline')
latex_vif.append(r'Variable & VIF \\')
latex_vif.append(r'\hline')
for _, vrow in vif_df.iterrows():
    vname = str(vrow['Variable']).replace('_', r'\_')
    vif_val = f"{vrow['VIF']:.2f}" if not pd.isna(vrow['VIF']) else '---'
    flag = r' $\dagger$' if not pd.isna(vrow['VIF']) and vrow['VIF'] > 5 else ''
    latex_vif.append(f"{vname} & {vif_val}{flag} \\\\")
latex_vif.append(r'\hline')
latex_vif.append(r'\multicolumn{2}{l}{\footnotesize $\dagger$ VIF $>$ 5 indicates potential multicollinearity.} \\')
latex_vif.append(r'\end{tabular}')
latex_vif.append(r'\end{table}')

with open(os.path.join(OUT_TABLES, 'tableS4_vif.tex'), 'w') as f:
    f.write('\n'.join(latex_vif))

# ─── Print Summary ───────────────────────────────────────────────────────────
print("\n" + "=" * 70)
print("REGRESSION SUMMARY")
print("=" * 70)

for comp in ['Short vs Recommended', 'Long vs Recommended']:
    print(f"\n{comp} (Model 3 - Fully Adjusted):")
    m3 = results_df[(results_df['Comparison'] == comp) & (results_df['Model'] == 'Model 3')].copy()
    m3_sig = m3[m3['q_value'] < 0.05]
    
    if len(m3_sig) > 0:
        print(f"  FDR-significant (q < 0.05):")
        for _, r in m3_sig.iterrows():
            direction = 'higher' if r['OR'] > 1 else 'lower'
            print(f"    {r['Nutrient']}: OR = {r['OR']:.2f} ({r['CI_lower']:.2f}-{r['CI_upper']:.2f}), p = {r['p_value']:.4f}, q = {r['q_value']:.4f} [{direction} odds]")
    else:
        print(f"  No nutrients reached FDR q < 0.05")
    
    m3_nom = m3[(m3['p_value'] < 0.05) & (m3['q_value'] >= 0.05)]
    if len(m3_nom) > 0:
        print(f"  Nominally significant only (p < 0.05, q >= 0.05):")
        for _, r in m3_nom.iterrows():
            direction = 'higher' if r['OR'] > 1 else 'lower'
            print(f"    {r['Nutrient']}: OR = {r['OR']:.2f} ({r['CI_lower']:.2f}-{r['CI_upper']:.2f}), p = {r['p_value']:.4f} [{direction} odds]")

# Print all Model 3 results
print(f"\nAll Model 3 Results:")
for comp in ['Short vs Recommended', 'Long vs Recommended']:
    print(f"\n  {comp}:")
    m3 = results_df[(results_df['Comparison'] == comp) & (results_df['Model'] == 'Model 3')]
    for _, r in m3.iterrows():
        star = '*' if r['q_value'] < 0.05 else ''
        print(f"    {r['Nutrient']:20s}: OR={r['OR']:.3f} ({r['CI_lower']:.3f}-{r['CI_upper']:.3f}), p={r['p_value']:.4f}, q={r['q_value']:.4f} {star}")

print(f"\nVIF Summary: max = {vif_df['VIF'].max():.2f}, any > 5: {(vif_df['VIF'] > 5).sum()}")

print(f"\nOutput files:")
for f in ['table2_short_sleep_regression.tex', 'table3_long_sleep_regression.tex', 
          'tableS4_vif.tex', 'regression_results_all.csv']:
    print(f"  {os.path.join(OUT_TABLES, f)}")
print("\nScript 2 complete.")
