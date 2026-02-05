#!/usr/bin/env python3
"""
Script 4: Subgroup Analyses
============================
Dietary Nutrient Intake and Sleep Duration: NHANES 2013-2018

Stratified analyses by:
  1. Sex (male/female)
  2. Race/Ethnicity (NHW, NHB, Hispanic, NHA)
  
Interaction tests for each nutrient x modifier.
"""

import os
import warnings
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.genmod.generalized_linear_model import GLM
from statsmodels.genmod import families

warnings.filterwarnings('ignore')

# ─── Paths ────────────────────────────────────────────────────────────────────
STUDY_DIR = '/study'
SCRIPTS_DIR = os.path.join(STUDY_DIR, '04-analysis', 'scripts')
OUT_TABLES = os.path.join(STUDY_DIR, '04-analysis', 'outputs', 'tables')
os.makedirs(OUT_TABLES, exist_ok=True)

print("=" * 70)
print("SCRIPT 4: Subgroup Analyses")
print("=" * 70)

# ─── Load Data ────────────────────────────────────────────────────────────────
print("\n[1/5] Loading analytic dataset...")
df = pd.read_csv(os.path.join(SCRIPTS_DIR, 'analytic_data.csv'))
print(f"  Analytic sample: N = {len(df):,}")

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

# ─── Prepare Covariates ──────────────────────────────────────────────────────
print("\n[2/5] Preparing variables...")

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

# Standardize nutrients
for nvar in NUTRIENTS.keys():
    w = df['WTMEC6YR'].values
    x = df[nvar].values
    wmean = np.average(x, weights=w)
    wvar = np.average((x - wmean)**2, weights=w)
    wsd = np.sqrt(wvar)
    df[f'{nvar}_z'] = (x - wmean) / wsd if wsd > 0 else 0

# Model 3 covariates (full adjustment)
base_covariates_sex = ['RIDAGEYR'] + race_dummies + educ_dummies + ['INDFMPIR', 'BMXBMI']
base_covariates_race = ['RIDAGEYR', 'sex_male'] + educ_dummies + ['INDFMPIR', 'BMXBMI']
full_covariates = ['RIDAGEYR', 'sex_male'] + race_dummies + educ_dummies + ['INDFMPIR', 'BMXBMI']

# Race groupings for subgroups
RACE_GROUPS = {
    'Non-Hispanic White': [3],
    'Non-Hispanic Black': [4],
    'Hispanic': [1, 2],
    'Non-Hispanic Asian': [6],
}

# ─── Helper ──────────────────────────────────────────────────────────────────

def run_weighted_logistic(df_sub, outcome_col, exposure_z, covariates, weight_col='WTMEC6YR'):
    """Survey-weighted binary logistic regression with normalized weights and robust SE."""
    y = df_sub[outcome_col].values
    X_cols = [exposure_z] + covariates
    X = df_sub[X_cols].values
    X = sm.add_constant(X)
    w_raw = df_sub[weight_col].values
    n = len(y)
    w_norm = w_raw / w_raw.sum() * n
    
    try:
        model = GLM(y, X, family=families.Binomial(), freq_weights=w_norm)
        result = model.fit(maxiter=100, method='IRLS', cov_type='HC1')
        
        beta = result.params[1]
        se = result.bse[1]
        p_val = result.pvalues[1]
        or_val = np.exp(beta)
        ci_lower = np.exp(beta - 1.96 * se)
        ci_upper = np.exp(beta + 1.96 * se)
        
        return {
            'OR': or_val, 'CI_lower': ci_lower, 'CI_upper': ci_upper,
            'p_value': p_val, 'n': n, 'converged': True,
        }
    except Exception as e:
        return {
            'OR': np.nan, 'CI_lower': np.nan, 'CI_upper': np.nan,
            'p_value': np.nan, 'n': n, 'converged': False,
        }


def run_interaction_test(df_sub, outcome_col, exposure_z, modifier_col, 
                         covariates, weight_col='WTMEC6YR'):
    """Test interaction between nutrient and modifier."""
    interaction_col = f'{exposure_z}_x_{modifier_col}'
    df_sub = df_sub.copy()
    df_sub[interaction_col] = df_sub[exposure_z] * df_sub[modifier_col]
    
    y = df_sub[outcome_col].values
    X_cols = [exposure_z, modifier_col, interaction_col] + covariates
    X = df_sub[X_cols].values
    X = sm.add_constant(X)
    w_raw = df_sub[weight_col].values
    n = len(y)
    w_norm = w_raw / w_raw.sum() * n
    
    try:
        model = GLM(y, X, family=families.Binomial(), freq_weights=w_norm)
        result = model.fit(maxiter=100, method='IRLS', cov_type='HC1')
        # Interaction coefficient is at index 3 (const, exposure, modifier, interaction)
        p_interaction = result.pvalues[3]
        return p_interaction
    except:
        return np.nan


# ─── Subgroup 1: Sex Stratification ──────────────────────────────────────────
print("\n[3/5] Running sex-stratified analyses...")

sex_results = []
sex_interaction_results = []

for nvar, nlabel in NUTRIENTS.items():
    exposure_z = f'{nvar}_z'
    
    # Add energy covariate for non-energy nutrients
    if nvar == 'DR1TKCAL':
        covs_sex = base_covariates_sex.copy()
        covs_full = full_covariates.copy()
    else:
        covs_sex = base_covariates_sex + ['DR1TKCAL']
        covs_full = full_covariates + ['DR1TKCAL']
    
    for sex_val, sex_label in [(1, 'Male'), (2, 'Female')]:
        for comp, comp_label in [
            ('Short (<7h)', 'Short vs Recommended'),
            ('Long (>9h)', 'Long vs Recommended'),
        ]:
            ref = 'Recommended (7-9h)'
            df_sub = df[df['RIAGENDR'] == sex_val].copy()
            df_sub = df_sub[df_sub['sleep_cat'].isin([comp, ref])].copy()
            
            if len(df_sub) < 30 or df_sub['sleep_cat'].nunique() < 2:
                sex_results.append({
                    'Nutrient': nlabel, 'Sex': sex_label, 'Comparison': comp_label,
                    'OR': np.nan, 'CI_lower': np.nan, 'CI_upper': np.nan,
                    'p_value': np.nan, 'n': len(df_sub), 'converged': False,
                })
                continue
            
            outcome_vals = (df_sub['sleep_cat'] == comp).astype(int)
            n_events = outcome_vals.sum()
            if n_events < 10:
                sex_results.append({
                    'Nutrient': nlabel, 'Sex': sex_label, 'Comparison': comp_label,
                    'OR': np.nan, 'CI_lower': np.nan, 'CI_upper': np.nan,
                    'p_value': np.nan, 'n': len(df_sub), 'converged': False,
                })
                continue
            
            df_sub['outcome'] = outcome_vals.values
            res = run_weighted_logistic(df_sub, 'outcome', exposure_z, covs_sex)
            sex_results.append({
                'Nutrient': nlabel, 'Nutrient_var': nvar,
                'Sex': sex_label, 'Comparison': comp_label, **res,
            })
    
    # Interaction test (nutrient x sex) - Short sleep
    for comp, comp_label in [
        ('Short (<7h)', 'Short vs Recommended'),
        ('Long (>9h)', 'Long vs Recommended'),
    ]:
        ref = 'Recommended (7-9h)'
        df_int = df[df['sleep_cat'].isin([comp, ref])].copy()
        df_int['outcome'] = (df_int['sleep_cat'] == comp).astype(int)
        
        if df_int['outcome'].sum() >= 20:
            p_int = run_interaction_test(df_int, 'outcome', exposure_z, 'sex_male', covs_full)
        else:
            p_int = np.nan
        
        sex_interaction_results.append({
            'Nutrient': nlabel, 'Comparison': comp_label,
            'p_interaction': p_int,
        })

sex_results_df = pd.DataFrame(sex_results)
sex_interaction_df = pd.DataFrame(sex_interaction_results)

print(f"  Sex-stratified results: {len(sex_results_df)} estimates")

# ─── Generate Table 4: Sex Subgroup ──────────────────────────────────────────
print("\n  Generating Table 4 (Sex Subgroup)...")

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

latex = []
latex.append(r'\begin{table}[htbp]')
latex.append(r'\centering')
latex.append(r'\caption{Sex-Stratified Associations Between Nutrient Intake and Sleep Duration (Model 3), NHANES 2013--2018}')
latex.append(r'\label{tab:sex_subgroup}')
latex.append(r'\resizebox{\textwidth}{!}{%')
latex.append(r'\begin{tabular}{l cc cc c cc cc c}')
latex.append(r'\hline')
latex.append(r' & \multicolumn{5}{c}{Short Sleep ($<$7h) vs. Recommended} & \multicolumn{5}{c}{Long Sleep ($>$9h) vs. Recommended} \\')
latex.append(r'\cmidrule(lr){2-6} \cmidrule(lr){7-11}')
latex.append(r' & \multicolumn{2}{c}{Male} & \multicolumn{2}{c}{Female} & $p_{int}$ & \multicolumn{2}{c}{Male} & \multicolumn{2}{c}{Female} & $p_{int}$ \\')
latex.append(r'\cmidrule(lr){2-3} \cmidrule(lr){4-5} \cmidrule(lr){7-8} \cmidrule(lr){9-10}')
latex.append(r'Nutrient & OR (95\% CI) & $p$ & OR (95\% CI) & $p$ & & OR (95\% CI) & $p$ & OR (95\% CI) & $p$ & \\')
latex.append(r'\hline')

for nvar, nlabel in NUTRIENTS.items():
    parts = [nlabel.replace('&', r'\&')]
    
    for comp_label in ['Short vs Recommended', 'Long vs Recommended']:
        for sex_label in ['Male', 'Female']:
            mask = ((sex_results_df['Nutrient'] == nlabel) & 
                    (sex_results_df['Sex'] == sex_label) &
                    (sex_results_df['Comparison'] == comp_label))
            if mask.sum() > 0:
                r = sex_results_df[mask].iloc[0]
                parts.append(format_or_ci(r))
                parts.append(format_p(r['p_value']))
            else:
                parts.extend(['---', '---'])
        
        # Interaction p-value
        int_mask = ((sex_interaction_df['Nutrient'] == nlabel) &
                    (sex_interaction_df['Comparison'] == comp_label))
        if int_mask.sum() > 0:
            p_int = sex_interaction_df[int_mask].iloc[0]['p_interaction']
            parts.append(format_p(p_int))
        else:
            parts.append('---')
    
    latex.append(' & '.join(parts) + r' \\')

latex.append(r'\hline')
latex.append(r'\multicolumn{11}{l}{\footnotesize OR per 1 SD increase in nutrient density. $p_{int}$ = interaction $p$-value (nutrient $\times$ sex).} \\')
latex.append(r'\multicolumn{11}{l}{\footnotesize Model 3: adjusted for age, race/ethnicity, education, income-to-poverty ratio, total energy, and BMI.} \\')
latex.append(r'\end{tabular}')
latex.append(r'}')
latex.append(r'\end{table}')

with open(os.path.join(OUT_TABLES, 'table4_sex_subgroup.tex'), 'w') as f:
    f.write('\n'.join(latex))

# ─── Subgroup 2: Race/Ethnicity Stratification ───────────────────────────────
print("\n[4/5] Running race/ethnicity-stratified analyses...")

race_results = []
race_interaction_results = []

for nvar, nlabel in NUTRIENTS.items():
    exposure_z = f'{nvar}_z'
    
    if nvar == 'DR1TKCAL':
        covs_race = base_covariates_race.copy()
        covs_full = full_covariates.copy()
    else:
        covs_race = base_covariates_race + ['DR1TKCAL']
        covs_full = full_covariates + ['DR1TKCAL']
    
    for race_label, race_codes in RACE_GROUPS.items():
        for comp, comp_label in [
            ('Short (<7h)', 'Short vs Recommended'),
            ('Long (>9h)', 'Long vs Recommended'),
        ]:
            ref = 'Recommended (7-9h)'
            df_sub = df[df['RIDRETH3'].isin(race_codes)].copy()
            df_sub = df_sub[df_sub['sleep_cat'].isin([comp, ref])].copy()
            
            if len(df_sub) < 30 or df_sub['sleep_cat'].nunique() < 2:
                race_results.append({
                    'Nutrient': nlabel, 'Race': race_label, 'Comparison': comp_label,
                    'OR': np.nan, 'CI_lower': np.nan, 'CI_upper': np.nan,
                    'p_value': np.nan, 'n': len(df_sub), 'converged': False,
                })
                continue
            
            outcome_vals = (df_sub['sleep_cat'] == comp).astype(int)
            n_events = outcome_vals.sum()
            if n_events < 10:
                race_results.append({
                    'Nutrient': nlabel, 'Race': race_label, 'Comparison': comp_label,
                    'OR': np.nan, 'CI_lower': np.nan, 'CI_upper': np.nan,
                    'p_value': np.nan, 'n': len(df_sub), 'converged': False,
                })
                continue
            
            df_sub['outcome'] = outcome_vals.values
            res = run_weighted_logistic(df_sub, 'outcome', exposure_z, covs_race)
            race_results.append({
                'Nutrient': nlabel, 'Nutrient_var': nvar,
                'Race': race_label, 'Comparison': comp_label, **res,
            })
    
    # Interaction test: nutrient x race (binary: NHW vs others)
    df_int_pool = df.copy()
    df_int_pool['race_nhw'] = (df_int_pool['RIDRETH3'] == 3).astype(int)
    
    for comp, comp_label in [
        ('Short (<7h)', 'Short vs Recommended'),
        ('Long (>9h)', 'Long vs Recommended'),
    ]:
        ref = 'Recommended (7-9h)'
        df_int = df_int_pool[df_int_pool['sleep_cat'].isin([comp, ref])].copy()
        df_int['outcome'] = (df_int['sleep_cat'] == comp).astype(int)
        
        if df_int['outcome'].sum() >= 20:
            p_int = run_interaction_test(df_int, 'outcome', exposure_z, 'race_nhw', covs_full)
        else:
            p_int = np.nan
        
        race_interaction_results.append({
            'Nutrient': nlabel, 'Comparison': comp_label,
            'p_interaction': p_int,
        })

race_results_df = pd.DataFrame(race_results)
race_interaction_df = pd.DataFrame(race_interaction_results)

print(f"  Race-stratified results: {len(race_results_df)} estimates")

# ─── Generate Table 5: Race Subgroup (Short sleep focus) ─────────────────────
print("\n[5/5] Generating Table 5 (Race/Ethnicity Subgroup)...")

# Short sleep table
for comp_label, comp_short, table_suffix in [
    ('Short vs Recommended', 'Short Sleep ($<$7h) vs. Recommended', 'short'),
    ('Long vs Recommended', 'Long Sleep ($>$9h) vs. Recommended', 'long'),
]:
    latex = []
    latex.append(r'\begin{table}[htbp]')
    latex.append(r'\centering')
    latex.append(r'\caption{Race/Ethnicity-Stratified Associations: ' + comp_short + ' (Model 3), NHANES 2013--2018}')
    latex.append(r'\label{tab:race_subgroup_' + table_suffix + '}')
    latex.append(r'\resizebox{\textwidth}{!}{%')
    latex.append(r'\begin{tabular}{l cccccccc c}')
    latex.append(r'\hline')
    
    race_headers = list(RACE_GROUPS.keys())
    header_cols = ' & '.join([f'\\multicolumn{{2}}{{c}}{{{rh}}}' for rh in race_headers])
    latex.append(f' & {header_cols} & $p_{{int}}$ \\\\')
    
    cmidrule_parts = []
    for i, _ in enumerate(race_headers):
        start = 2 + i * 2
        end = start + 1
        cmidrule_parts.append(f'\\cmidrule(lr){{{start}-{end}}}')
    latex.append(' '.join(cmidrule_parts))
    
    sub_headers = ' & '.join([r'OR (95\% CI) & $p$'] * len(race_headers))
    latex.append(f'Nutrient & {sub_headers} & \\\\')
    latex.append(r'\hline')
    
    for nvar, nlabel in NUTRIENTS.items():
        parts = [nlabel.replace('&', r'\&')]
        
        for race_label in race_headers:
            mask = ((race_results_df['Nutrient'] == nlabel) &
                    (race_results_df['Race'] == race_label) &
                    (race_results_df['Comparison'] == comp_label))
            if mask.sum() > 0:
                r = race_results_df[mask].iloc[0]
                parts.append(format_or_ci(r))
                parts.append(format_p(r['p_value']))
            else:
                parts.extend(['---', '---'])
        
        # Interaction
        int_mask = ((race_interaction_df['Nutrient'] == nlabel) &
                    (race_interaction_df['Comparison'] == comp_label))
        if int_mask.sum() > 0:
            p_int = race_interaction_df[int_mask].iloc[0]['p_interaction']
            parts.append(format_p(p_int))
        else:
            parts.append('---')
        
        latex.append(' & '.join(parts) + r' \\')
    
    latex.append(r'\hline')
    latex.append(r'\multicolumn{10}{l}{\footnotesize OR per 1 SD increase. $p_{int}$ = interaction (nutrient $\times$ NHW vs. others).} \\')
    latex.append(r'\end{tabular}')
    latex.append(r'}')
    latex.append(r'\end{table}')
    
    fname = f'table5_race_subgroup_{table_suffix}.tex'
    with open(os.path.join(OUT_TABLES, fname), 'w') as f:
        f.write('\n'.join(latex))
    print(f"  Saved: {fname}")

# Save all subgroup results to CSV
sex_results_df.to_csv(os.path.join(OUT_TABLES, 'subgroup_sex_results.csv'), index=False)
race_results_df.to_csv(os.path.join(OUT_TABLES, 'subgroup_race_results.csv'), index=False)
sex_interaction_df.to_csv(os.path.join(OUT_TABLES, 'interaction_sex_results.csv'), index=False)
race_interaction_df.to_csv(os.path.join(OUT_TABLES, 'interaction_race_results.csv'), index=False)

# ─── Summary ──────────────────────────────────────────────────────────────────
print("\n" + "=" * 70)
print("SUBGROUP ANALYSIS SUMMARY")
print("=" * 70)

# Significant sex interactions (p < 0.10)
print("\nSex interactions (p < 0.10):")
sig_sex_int = sex_interaction_df[sex_interaction_df['p_interaction'] < 0.10]
if len(sig_sex_int) > 0:
    for _, r in sig_sex_int.iterrows():
        print(f"  {r['Nutrient']} ({r['Comparison']}): p_int = {r['p_interaction']:.4f}")
else:
    print("  None")

# Significant race interactions (p < 0.10) 
print("\nRace interactions (p < 0.10):")
sig_race_int = race_interaction_df[race_interaction_df['p_interaction'] < 0.10]
if len(sig_race_int) > 0:
    for _, r in sig_race_int.iterrows():
        print(f"  {r['Nutrient']} ({r['Comparison']}): p_int = {r['p_interaction']:.4f}")
else:
    print("  None")

# Notable sex-stratified findings
print("\nNotable sex-stratified findings (Short sleep, p < 0.05):")
sex_short_sig = sex_results_df[(sex_results_df['Comparison'] == 'Short vs Recommended') & 
                                (sex_results_df['p_value'] < 0.05)]
for _, r in sex_short_sig.iterrows():
    direction = 'higher' if r['OR'] > 1 else 'lower'
    print(f"  {r['Sex']}: {r['Nutrient']} OR = {r['OR']:.2f} ({r['CI_lower']:.2f}-{r['CI_upper']:.2f}), p = {r['p_value']:.4f} [{direction}]")

print(f"\nOutput files:")
for f in ['table4_sex_subgroup.tex', 'table5_race_subgroup_short.tex', 
          'table5_race_subgroup_long.tex', 'subgroup_sex_results.csv',
          'subgroup_race_results.csv']:
    print(f"  {os.path.join(OUT_TABLES, f)}")
print("\nScript 4 complete.")
