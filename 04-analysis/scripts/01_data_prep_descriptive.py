#!/usr/bin/env python3
"""
Script 1: Data Preparation, STROBE Flow Diagram, and Descriptive Statistics
===========================================================================
Dietary Nutrient Intake and Sleep Duration: NHANES 2013-2018

This script:
  1. Loads and merges NHANES data across 3 cycles (H, I, J)
  2. Applies inclusion/exclusion criteria with STROBE tracking
  3. Creates derived variables (sleep categories, nutrient densities)
  4. Removes outliers (|z| > 4, iterative)
  5. Generates STROBE flow diagram (PNG)
  6. Generates Table 1: weighted descriptive statistics by sleep category
  7. Saves the analytic dataset for downstream scripts
"""

import os
import sys
import json
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from scipy import stats

warnings.filterwarnings('ignore')

# ─── Paths ────────────────────────────────────────────────────────────────────
DATA_DIR = '/data'
STUDY_DIR = '/study'
OUT_TABLES = os.path.join(STUDY_DIR, '04-analysis', 'outputs', 'tables')
OUT_FIGS = os.path.join(STUDY_DIR, '04-analysis', 'outputs', 'figures')
SCRIPTS_DIR = os.path.join(STUDY_DIR, '04-analysis', 'scripts')

os.makedirs(OUT_TABLES, exist_ok=True)
os.makedirs(OUT_FIGS, exist_ok=True)

# ─── Variable Definitions ─────────────────────────────────────────────────────
CYCLES = {
    'H': '2013-2014',
    'I': '2015-2016',
    'J': '2017-2018',
}

DEMO_VARS = ['SEQN', 'RIDAGEYR', 'RIAGENDR', 'RIDRETH3', 'DMDEDUC2',
             'INDFMPIR', 'RIDSTATR', 'RIDEXPRG', 'WTMEC2YR', 'SDMVPSU', 'SDMVSTRA']

DIET_VARS = ['SEQN', 'DR1DRSTZ', 'DR1TKCAL', 'DR1TPROT', 'DR1TCARB',
             'DR1TSUGR', 'DR1TFIBE', 'DR1TTFAT', 'DR1TSFAT', 'DR1TCAFF',
             'DR1TVD', 'DR1TMAGN', 'DR1TVB6', 'DR1TVB12', 'DR1TIRON',
             'DR1TCALC', 'DR1TZINC']

SLQ_VARS = ['SEQN', 'SLD010H', 'SLQ050', 'SLQ060']
BMX_VARS = ['SEQN', 'BMXBMI']

NUTRIENT_RAW = ['DR1TPROT', 'DR1TCARB', 'DR1TSUGR', 'DR1TFIBE', 'DR1TTFAT',
                'DR1TSFAT', 'DR1TVD', 'DR1TMAGN', 'DR1TVB6', 'DR1TVB12',
                'DR1TIRON', 'DR1TCALC', 'DR1TZINC']

NUTRIENT_LABELS = {
    'DR1TKCAL': 'Total Energy (kcal)',
    'DR1TPROT': 'Protein (g)',
    'DR1TCARB': 'Carbohydrates (g)',
    'DR1TSUGR': 'Total Sugars (g)',
    'DR1TFIBE': 'Dietary Fiber (g)',
    'DR1TTFAT': 'Total Fat (g)',
    'DR1TSFAT': 'Saturated Fat (g)',
    'DR1TCAFF': 'Caffeine (mg)',
    'DR1TVD': 'Vitamin D (mcg)',
    'DR1TMAGN': 'Magnesium (mg)',
    'DR1TVB6': 'Vitamin B6 (mg)',
    'DR1TVB12': 'Vitamin B12 (mcg)',
    'DR1TIRON': 'Iron (mg)',
    'DR1TCALC': 'Calcium (mg)',
    'DR1TZINC': 'Zinc (mg)',
}

DENSITY_LABELS = {
    'PROT_density': 'Protein (g/1000 kcal)',
    'CARB_density': 'Carbohydrates (g/1000 kcal)',
    'SUGR_density': 'Total Sugars (g/1000 kcal)',
    'FIBE_density': 'Dietary Fiber (g/1000 kcal)',
    'TFAT_density': 'Total Fat (g/1000 kcal)',
    'SFAT_density': 'Saturated Fat (g/1000 kcal)',
    'VD_density': 'Vitamin D (mcg/1000 kcal)',
    'MAGN_density': 'Magnesium (mg/1000 kcal)',
    'VB6_density': 'Vitamin B6 (mg/1000 kcal)',
    'VB12_density': 'Vitamin B12 (mcg/1000 kcal)',
    'IRON_density': 'Iron (mg/1000 kcal)',
    'CALC_density': 'Calcium (mg/1000 kcal)',
    'ZINC_density': 'Zinc (mg/1000 kcal)',
}

RACE_LABELS = {
    1: 'Mexican American',
    2: 'Other Hispanic',
    3: 'Non-Hispanic White',
    4: 'Non-Hispanic Black',
    6: 'Non-Hispanic Asian',
    7: 'Other/Multi-Racial',
}

EDUC_LABELS = {
    1: 'Less than 9th Grade',
    2: '9-11th Grade',
    3: 'High School/GED',
    4: 'Some College/AA',
    5: 'College Graduate+',
}

SEX_LABELS = {1: 'Male', 2: 'Female'}

# ─── Helper Functions ─────────────────────────────────────────────────────────

def load_and_append(prefix, varlist):
    """Load CSV files for 3 NHANES cycles and append."""
    frames = []
    for suffix, cycle_name in CYCLES.items():
        fpath = os.path.join(DATA_DIR, f'{prefix}_{suffix}.csv')
        df = pd.read_csv(fpath, usecols=lambda c: c in varlist, low_memory=False)
        df['cycle'] = cycle_name
        frames.append(df)
    combined = pd.concat(frames, ignore_index=True)
    return combined


def weighted_mean_se(series, weights):
    """Compute survey-weighted mean and SE."""
    mask = series.notna() & weights.notna() & (weights > 0)
    x = series[mask].values
    w = weights[mask].values
    if len(x) == 0:
        return np.nan, np.nan
    wm = np.average(x, weights=w)
    # Approximate SE using linearization
    n = len(x)
    if n <= 1:
        return wm, np.nan
    # Weighted variance
    sum_w = w.sum()
    wvar = np.average((x - wm) ** 2, weights=w)
    se = np.sqrt(wvar / n)
    return wm, se


def weighted_proportion(series, weights, categories=None):
    """Compute survey-weighted proportions."""
    mask = series.notna() & weights.notna() & (weights > 0)
    s = series[mask]
    w = weights[mask]
    if categories is None:
        categories = sorted(s.unique())
    props = {}
    total_w = w.sum()
    for cat in categories:
        cat_w = w[s == cat].sum()
        props[cat] = cat_w / total_w * 100 if total_w > 0 else 0
    return props


# ─── Step 1: Load Data ───────────────────────────────────────────────────────
print("=" * 70)
print("SCRIPT 1: Data Preparation and Descriptive Statistics")
print("=" * 70)

print("\n[1/7] Loading NHANES data files...")
demo = load_and_append('DEMO', DEMO_VARS + ['cycle'])
diet = load_and_append('DR1TOT', DIET_VARS + ['cycle'])
slq = load_and_append('SLQ', SLQ_VARS + ['cycle'])
bmx = load_and_append('BMX', BMX_VARS + ['cycle'])

print(f"  DEMO: {len(demo):,} rows")
print(f"  DR1TOT: {len(diet):,} rows")
print(f"  SLQ: {len(slq):,} rows")
print(f"  BMX: {len(bmx):,} rows")

# ─── Step 2: Merge ───────────────────────────────────────────────────────────
print("\n[2/7] Merging datasets on SEQN...")
# Drop cycle column from non-demo datasets to avoid conflicts
df = demo.merge(diet.drop(columns=['cycle']), on='SEQN', how='inner')
df = df.merge(slq.drop(columns=['cycle']), on='SEQN', how='inner')
df = df.merge(bmx.drop(columns=['cycle']), on='SEQN', how='inner')
print(f"  Merged dataset: {len(df):,} rows")

# ─── Step 3: Apply Exclusion Criteria (STROBE) ──────────────────────────────
print("\n[3/7] Applying inclusion/exclusion criteria...")
flow = []  # Track (step_name, n_before, n_excluded, n_after)

n0 = len(df)
flow.append(('Total NHANES participants (3 cycles, merged)', n0, 0, n0))

# Step: Age < 20
n_before = len(df)
df = df[df['RIDAGEYR'] >= 20]
n_excl = n_before - len(df)
flow.append(('Exclude: Age < 20 years', n_before, n_excl, len(df)))

# Step: RIDSTATR != 2
n_before = len(df)
df = df[df['RIDSTATR'] == 2]
n_excl = n_before - len(df)
flow.append(('Exclude: Not MEC examined (RIDSTATR != 2)', n_before, n_excl, len(df)))

# Step: Unreliable dietary recall
n_before = len(df)
df = df[df['DR1DRSTZ'] == 1]
n_excl = n_before - len(df)
flow.append(('Exclude: Unreliable dietary recall (DR1DRSTZ != 1)', n_before, n_excl, len(df)))

# Step: Invalid sleep data
n_before = len(df)
df = df[df['SLD010H'].notna()]
df = df[~df['SLD010H'].isin([77, 99])]
df = df[(df['SLD010H'] >= 2) & (df['SLD010H'] <= 11)]
n_excl = n_before - len(df)
flow.append(('Exclude: Invalid sleep duration (missing, 77, 99, or <2/>11h)', n_before, n_excl, len(df)))

# Step: Pregnant women
n_before = len(df)
if 'RIDEXPRG' in df.columns:
    df = df[df['RIDEXPRG'] != 1]
n_excl = n_before - len(df)
flow.append(('Exclude: Pregnant women (RIDEXPRG == 1)', n_before, n_excl, len(df)))

# Step: Implausible energy intake
n_before = len(df)
mask_female_extreme = (df['RIAGENDR'] == 2) & ((df['DR1TKCAL'] < 500) | (df['DR1TKCAL'] > 5000))
mask_male_extreme = (df['RIAGENDR'] == 1) & ((df['DR1TKCAL'] < 500) | (df['DR1TKCAL'] > 8000))
df = df[~(mask_female_extreme | mask_male_extreme)]
n_excl = n_before - len(df)
flow.append(('Exclude: Implausible energy intake', n_before, n_excl, len(df)))

# Step: Zero/missing MEC weight
n_before = len(df)
df = df[df['WTMEC2YR'].notna() & (df['WTMEC2YR'] > 0)]
n_excl = n_before - len(df)
flow.append(('Exclude: Missing/zero MEC weight', n_before, n_excl, len(df)))

# ─── Step 4: Create Derived Variables ────────────────────────────────────────
print("\n[4/7] Creating derived variables...")

# Adjusted weight for 3-cycle pooling
df['WTMEC6YR'] = df['WTMEC2YR'] / 3.0

# Sleep categories
df['sleep_cat'] = pd.cut(
    df['SLD010H'],
    bins=[0, 6.999, 9.001, 12],
    labels=['Short (<7h)', 'Recommended (7-9h)', 'Long (>9h)'],
    right=True
)
# Numeric version for regression
df['sleep_cat_num'] = df['SLD010H'].apply(
    lambda x: 0 if x < 7 else (1 if x <= 9 else 2)
)

# Nutrient densities (per 1000 kcal) - only for non-caffeine nutrients
density_map = {
    'PROT_density': 'DR1TPROT',
    'CARB_density': 'DR1TCARB',
    'SUGR_density': 'DR1TSUGR',
    'FIBE_density': 'DR1TFIBE',
    'TFAT_density': 'DR1TTFAT',
    'SFAT_density': 'DR1TSFAT',
    'VD_density': 'DR1TVD',
    'MAGN_density': 'DR1TMAGN',
    'VB6_density': 'DR1TVB6',
    'VB12_density': 'DR1TVB12',
    'IRON_density': 'DR1TIRON',
    'CALC_density': 'DR1TCALC',
    'ZINC_density': 'DR1TZINC',
}

for dens_name, raw_name in density_map.items():
    df[dens_name] = df[raw_name] / df['DR1TKCAL'] * 1000

# Caffeine stays as absolute intake
# Total energy stays as-is (covariate in adjusted models)

print(f"  Created {len(density_map)} nutrient density variables")
print(f"  Sleep category distribution:")
print(f"    {df['sleep_cat'].value_counts().to_dict()}")

# ─── Step 5: Outlier Removal (|z| > 4, iterative) ───────────────────────────
print("\n[5/7] Removing outliers (|z| > 4, iterative)...")

# Continuous variables to screen
continuous_vars = (
    ['RIDAGEYR', 'BMXBMI', 'INDFMPIR', 'DR1TKCAL', 'DR1TCAFF'] +
    list(density_map.keys())
)

# First drop rows with missing values in continuous vars needed for analysis
# (this is listwise deletion for covariates)
covariate_cols = ['RIDAGEYR', 'RIAGENDR', 'RIDRETH3', 'DMDEDUC2',
                  'INDFMPIR', 'BMXBMI', 'SDMVPSU', 'SDMVSTRA']
all_analysis_cols = covariate_cols + ['DR1TKCAL', 'DR1TCAFF', 'SLD010H'] + list(density_map.keys())

n_before = len(df)
df = df.dropna(subset=all_analysis_cols)
n_excl = n_before - len(df)
flow.append(('Exclude: Missing covariates (listwise deletion)', n_before, n_excl, len(df)))

# Exclude education categories with <5% membership
n_before = len(df)
educ_counts = df['DMDEDUC2'].value_counts(normalize=True)
small_educ = educ_counts[educ_counts < 0.05].index.tolist()
if small_educ:
    # Collapse levels 1 and 2 if either is <5%
    if 1 in small_educ or 2 in small_educ:
        df.loc[df['DMDEDUC2'].isin([1, 2]), 'DMDEDUC2'] = 12  # Combined "Less than HS"
        EDUC_LABELS[12] = 'Less than High School'
    # If still small levels exist, exclude
    educ_counts2 = df['DMDEDUC2'].value_counts(normalize=True)
    still_small = educ_counts2[educ_counts2 < 0.05].index.tolist()
    if still_small:
        df = df[~df['DMDEDUC2'].isin(still_small)]

# Race/ethnicity: check <5% levels
race_counts = df['RIDRETH3'].value_counts(normalize=True)
small_race = race_counts[race_counts < 0.05].index.tolist()
if small_race:
    df = df[~df['RIDRETH3'].isin(small_race)]

n_excl = n_before - len(df)
flow.append(('Exclude: Rare categorical levels (<5%)', n_before, n_excl, len(df)))

# Iterative outlier removal
outlier_details = {}
total_outlier_removed = 0
iteration = 0
max_iter = 10

while iteration < max_iter:
    iteration += 1
    outlier_mask = pd.Series(False, index=df.index)
    
    for var in continuous_vars:
        if var not in df.columns:
            continue
        vals = df[var]
        if vals.std() == 0:
            continue
        z = (vals - vals.mean()) / vals.std()
        var_outliers = z.abs() > 4
        n_var_outliers = var_outliers.sum()
        if n_var_outliers > 0:
            if var not in outlier_details:
                outlier_details[var] = 0
            outlier_details[var] += n_var_outliers
        outlier_mask = outlier_mask | var_outliers
    
    n_removed = outlier_mask.sum()
    if n_removed == 0:
        break
    
    total_outlier_removed += n_removed
    df = df[~outlier_mask]
    print(f"  Iteration {iteration}: removed {n_removed} outliers")

n_after_outlier = len(df)
flow.append(('Exclude: Extreme outliers (|z| > 4, iterative)', 
             n_after_outlier + total_outlier_removed, total_outlier_removed, n_after_outlier))

print(f"  Total outliers removed: {total_outlier_removed}")
print(f"  Final analytic sample: {len(df):,}")

# Final flow entry
flow.append(('FINAL ANALYTIC SAMPLE', len(df), 0, len(df)))

# ─── Save flow data ──────────────────────────────────────────────────────────
flow_df = pd.DataFrame(flow, columns=['Step', 'N_Before', 'N_Excluded', 'N_After'])
flow_df.to_csv(os.path.join(OUT_TABLES, 'strobe_flow_data.csv'), index=False)

# Save outlier details
outlier_df = pd.DataFrame([
    {'Variable': NUTRIENT_LABELS.get(v, DENSITY_LABELS.get(v, v)), 'N_Outliers': n}
    for v, n in outlier_details.items()
]).sort_values('N_Outliers', ascending=False)
outlier_df.to_csv(os.path.join(OUT_TABLES, 'outlier_removal_details.csv'), index=False)

# ─── Save analytic dataset for downstream scripts ────────────────────────────
analytic_path = os.path.join(SCRIPTS_DIR, 'analytic_data.csv')
df.to_csv(analytic_path, index=False)
print(f"\n  Analytic dataset saved: {analytic_path}")

# ─── Step 6: STROBE Flow Diagram ─────────────────────────────────────────────
print("\n[6/7] Generating STROBE flow diagram...")

fig, ax = plt.subplots(figsize=(10, 14))
ax.set_xlim(0, 10)
ax.set_ylim(0, 20)
ax.axis('off')
ax.set_title('Figure 1: STROBE Participant Flow Diagram', fontsize=14, fontweight='bold', pad=20)

# Box properties
main_box = dict(boxstyle='round,pad=0.5', facecolor='#E8F4FD', edgecolor='#2C3E50', linewidth=1.5)
excl_box = dict(boxstyle='round,pad=0.4', facecolor='#FDEDEC', edgecolor='#C0392B', linewidth=1.0)
final_box = dict(boxstyle='round,pad=0.5', facecolor='#E8F8F5', edgecolor='#1ABC9C', linewidth=2.0)

y_pos = 19
x_main = 3.5
x_excl = 8.0

# Starting box
ax.text(x_main, y_pos, f"NHANES 2013-2018\nTotal Participants (3 cycles, merged)\nN = {flow[0][1]:,}",
        ha='center', va='center', fontsize=10, bbox=main_box)

y_pos -= 1.3

for i, (step, n_before, n_excl, n_after) in enumerate(flow[1:]):
    if 'FINAL' in step:
        continue
    if n_excl == 0:
        continue
    
    # Arrow down
    ax.annotate('', xy=(x_main, y_pos + 0.3), xytext=(x_main, y_pos + 0.9),
                arrowprops=dict(arrowstyle='->', color='#2C3E50', lw=1.5))
    
    # Exclusion box on right
    excl_text = f"{step}\n(n = {n_excl:,})"
    ax.text(x_excl, y_pos + 0.6, excl_text,
            ha='center', va='center', fontsize=7.5, bbox=excl_box)
    
    # Arrow from main to exclusion
    ax.annotate('', xy=(x_excl - 1.5, y_pos + 0.6), xytext=(x_main + 1.8, y_pos + 0.6),
                arrowprops=dict(arrowstyle='->', color='#C0392B', lw=1.0))
    
    # Remaining box
    ax.text(x_main, y_pos, f"Remaining: N = {n_after:,}",
            ha='center', va='center', fontsize=9, bbox=main_box)
    
    y_pos -= 1.6

# Final analytic sample
y_pos -= 0.3
ax.annotate('', xy=(x_main, y_pos + 0.3), xytext=(x_main, y_pos + 0.9),
            arrowprops=dict(arrowstyle='->', color='#1ABC9C', lw=2))

# Sleep category breakdown
sleep_counts = df['sleep_cat'].value_counts()
short_n = sleep_counts.get('Short (<7h)', 0)
rec_n = sleep_counts.get('Recommended (7-9h)', 0)
long_n = sleep_counts.get('Long (>9h)', 0)

final_text = (f"FINAL ANALYTIC SAMPLE\nN = {len(df):,}\n\n"
              f"Short Sleep (<7h): n = {short_n:,}\n"
              f"Recommended (7-9h): n = {rec_n:,}\n"
              f"Long Sleep (>9h): n = {long_n:,}")
ax.text(x_main, y_pos - 0.5, final_text,
        ha='center', va='center', fontsize=10, bbox=final_box)

plt.tight_layout()
fig.savefig(os.path.join(OUT_FIGS, 'strobe_flow_diagram.png'), dpi=300, bbox_inches='tight')
plt.close()
print("  STROBE flow diagram saved.")

# ─── Step 7: Table 1 — Descriptive Statistics ────────────────────────────────
print("\n[7/7] Generating Table 1: Weighted Descriptive Statistics...")

sleep_groups = {
    'Short (<7h)': df[df['sleep_cat'] == 'Short (<7h)'],
    'Recommended (7-9h)': df[df['sleep_cat'] == 'Recommended (7-9h)'],
    'Long (>9h)': df[df['sleep_cat'] == 'Long (>9h)'],
}

# ── Continuous variables for Table 1 ──
cont_vars_table1 = [
    ('RIDAGEYR', 'Age (years)'),
    ('BMXBMI', 'Body Mass Index (kg/m2)'),
    ('INDFMPIR', 'Income-to-Poverty Ratio'),
    ('DR1TKCAL', 'Total Energy (kcal)'),
    ('DR1TPROT', 'Protein (g)'),
    ('DR1TCARB', 'Carbohydrates (g)'),
    ('DR1TSUGR', 'Total Sugars (g)'),
    ('DR1TFIBE', 'Dietary Fiber (g)'),
    ('DR1TTFAT', 'Total Fat (g)'),
    ('DR1TSFAT', 'Saturated Fat (g)'),
    ('DR1TCAFF', 'Caffeine (mg)'),
    ('DR1TVD', 'Vitamin D (mcg)'),
    ('DR1TMAGN', 'Magnesium (mg)'),
    ('DR1TVB6', 'Vitamin B6 (mg)'),
    ('DR1TVB12', 'Vitamin B12 (mcg)'),
    ('DR1TIRON', 'Iron (mg)'),
    ('DR1TCALC', 'Calcium (mg)'),
    ('DR1TZINC', 'Zinc (mg)'),
    ('PROT_density', 'Protein (g/1000 kcal)'),
    ('CARB_density', 'Carbohydrates (g/1000 kcal)'),
    ('SUGR_density', 'Total Sugars (g/1000 kcal)'),
    ('FIBE_density', 'Dietary Fiber (g/1000 kcal)'),
    ('TFAT_density', 'Total Fat (g/1000 kcal)'),
    ('SFAT_density', 'Saturated Fat (g/1000 kcal)'),
    ('VD_density', 'Vitamin D (mcg/1000 kcal)'),
    ('MAGN_density', 'Magnesium (mg/1000 kcal)'),
    ('VB6_density', 'Vitamin B6 (mg/1000 kcal)'),
    ('VB12_density', 'Vitamin B12 (mcg/1000 kcal)'),
    ('IRON_density', 'Iron (mg/1000 kcal)'),
    ('CALC_density', 'Calcium (mg/1000 kcal)'),
    ('ZINC_density', 'Zinc (mg/1000 kcal)'),
]

# Build Table 1 data
table1_rows = []

# Sample size row
row = {'Variable': 'N (unweighted)'}
row['Overall'] = f"{len(df):,}"
for gname, gdf in sleep_groups.items():
    row[gname] = f"{len(gdf):,}"
table1_rows.append(row)

# Weighted N
row = {'Variable': 'N (weighted, millions)'}
row['Overall'] = f"{df['WTMEC6YR'].sum() / 1e6:.1f}"
for gname, gdf in sleep_groups.items():
    row[gname] = f"{gdf['WTMEC6YR'].sum() / 1e6:.1f}"
table1_rows.append(row)

# Continuous variables
for var, label in cont_vars_table1:
    row = {'Variable': label}
    # Overall
    m, se = weighted_mean_se(df[var], df['WTMEC6YR'])
    row['Overall'] = f"{m:.2f} ({se:.2f})"
    # By group
    for gname, gdf in sleep_groups.items():
        m, se = weighted_mean_se(gdf[var], gdf['WTMEC6YR'])
        row[gname] = f"{m:.2f} ({se:.2f})"
    table1_rows.append(row)

# Categorical variables
# Sex
row = {'Variable': 'Sex, % Male'}
overall_props = weighted_proportion(df['RIAGENDR'], df['WTMEC6YR'])
row['Overall'] = f"{overall_props.get(1, 0):.1f}"
for gname, gdf in sleep_groups.items():
    gprops = weighted_proportion(gdf['RIAGENDR'], gdf['WTMEC6YR'])
    row[gname] = f"{gprops.get(1, 0):.1f}"
table1_rows.append(row)

# Race/ethnicity
for rcode, rlabel in sorted(RACE_LABELS.items()):
    if rcode not in df['RIDRETH3'].unique():
        continue
    row = {'Variable': f'  {rlabel}, %'}
    overall_props = weighted_proportion(df['RIDRETH3'], df['WTMEC6YR'])
    row['Overall'] = f"{overall_props.get(rcode, 0):.1f}"
    for gname, gdf in sleep_groups.items():
        gprops = weighted_proportion(gdf['RIDRETH3'], gdf['WTMEC6YR'])
        row[gname] = f"{gprops.get(rcode, 0):.1f}"
    table1_rows.append(row)

# Education
active_educ = sorted(df['DMDEDUC2'].unique())
all_educ_labels = {**EDUC_LABELS}
for ecode in active_educ:
    elabel = all_educ_labels.get(ecode, f'Education {int(ecode)}')
    row = {'Variable': f'  {elabel}, %'}
    overall_props = weighted_proportion(df['DMDEDUC2'], df['WTMEC6YR'])
    row['Overall'] = f"{overall_props.get(ecode, 0):.1f}"
    for gname, gdf in sleep_groups.items():
        gprops = weighted_proportion(gdf['DMDEDUC2'], gdf['WTMEC6YR'])
        row[gname] = f"{gprops.get(ecode, 0):.1f}"
    table1_rows.append(row)

table1_df = pd.DataFrame(table1_rows)
table1_df = table1_df[['Variable', 'Overall', 'Short (<7h)', 'Recommended (7-9h)', 'Long (>9h)']]

# ── Save as LaTeX ──
latex_lines = []
latex_lines.append(r'\begin{table}[htbp]')
latex_lines.append(r'\centering')
latex_lines.append(r'\caption{Weighted Descriptive Statistics by Sleep Duration Category, NHANES 2013--2018}')
latex_lines.append(r'\label{tab:descriptive}')
latex_lines.append(r'\resizebox{\textwidth}{!}{%')
latex_lines.append(r'\begin{tabular}{lcccc}')
latex_lines.append(r'\hline')
latex_lines.append(r'Variable & Overall & Short ($<$7h) & Recommended (7--9h) & Long ($>$9h) \\')
latex_lines.append(r'\hline')

for _, r in table1_df.iterrows():
    var_escaped = r['Variable'].replace('%', r'\%').replace('&', r'\&').replace('_', r'\_')
    # Check if it's a header-type row
    if 'N (' in r['Variable']:
        latex_lines.append(r'\textbf{' + var_escaped + '} & ' +
                         ' & '.join([str(r[c]) for c in ['Overall', 'Short (<7h)', 'Recommended (7-9h)', 'Long (>9h)']]) +
                         r' \\')
    elif r['Variable'].startswith('  '):
        latex_lines.append(r'\quad ' + var_escaped.strip() + ' & ' +
                         ' & '.join([str(r[c]) for c in ['Overall', 'Short (<7h)', 'Recommended (7-9h)', 'Long (>9h)']]) +
                         r' \\')
    else:
        latex_lines.append(var_escaped + ' & ' +
                         ' & '.join([str(r[c]) for c in ['Overall', 'Short (<7h)', 'Recommended (7-9h)', 'Long (>9h)']]) +
                         r' \\')

latex_lines.append(r'\hline')
latex_lines.append(r'\multicolumn{5}{l}{\footnotesize Values are survey-weighted mean (SE) for continuous variables and survey-weighted \% for categorical variables.} \\')
latex_lines.append(r'\multicolumn{5}{l}{\footnotesize Survey weights adjusted for 3-cycle pooling (WTMEC2YR/3). N is unweighted count.} \\')
latex_lines.append(r'\end{tabular}')
latex_lines.append(r'}')
latex_lines.append(r'\end{table}')

with open(os.path.join(OUT_TABLES, 'table1_descriptive.tex'), 'w') as f:
    f.write('\n'.join(latex_lines))

# Also save as CSV for easy reference
table1_df.to_csv(os.path.join(OUT_TABLES, 'table1_descriptive.csv'), index=False)

# ── Save outlier details as LaTeX ──
latex_outlier = []
latex_outlier.append(r'\begin{table}[htbp]')
latex_outlier.append(r'\centering')
latex_outlier.append(r'\caption{Outlier Removal Counts by Variable ($|z| > 4$)}')
latex_outlier.append(r'\label{tab:outliers}')
latex_outlier.append(r'\begin{tabular}{lr}')
latex_outlier.append(r'\hline')
latex_outlier.append(r'Variable & Observations Removed \\')
latex_outlier.append(r'\hline')
for _, orow in outlier_df.iterrows():
    vname = str(orow['Variable']).replace('_', r'\_').replace('%', r'\%')
    latex_outlier.append(f"{vname} & {int(orow['N_Outliers'])} \\\\")
latex_outlier.append(r'\hline')
latex_outlier.append(f"\\textbf{{Total unique observations removed}} & \\textbf{{{total_outlier_removed}}} \\\\")
latex_outlier.append(r'\hline')
latex_outlier.append(r'\end{tabular}')
latex_outlier.append(r'\end{table}')

with open(os.path.join(OUT_TABLES, 'tableS2_outlier_counts.tex'), 'w') as f:
    f.write('\n'.join(latex_outlier))

# ─── Print Summary ───────────────────────────────────────────────────────────
print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)
print(f"\nFinal analytic sample: N = {len(df):,}")
print(f"Weighted population (millions): {df['WTMEC6YR'].sum() / 1e6:.1f}")
print(f"\nSleep category distribution (unweighted):")
for cat in ['Short (<7h)', 'Recommended (7-9h)', 'Long (>9h)']:
    n = (df['sleep_cat'] == cat).sum()
    pct = n / len(df) * 100
    print(f"  {cat}: n = {n:,} ({pct:.1f}%)")

print(f"\nSTROBE Flow:")
for step, n_before, n_excl, n_after in flow:
    if n_excl > 0:
        print(f"  {step}: -{n_excl:,} -> N = {n_after:,}")

print(f"\nOutput files:")
print(f"  {os.path.join(OUT_FIGS, 'strobe_flow_diagram.png')}")
print(f"  {os.path.join(OUT_TABLES, 'table1_descriptive.tex')}")
print(f"  {os.path.join(OUT_TABLES, 'table1_descriptive.csv')}")
print(f"  {os.path.join(OUT_TABLES, 'tableS2_outlier_counts.tex')}")
print(f"  {analytic_path}")
print("\nScript 1 complete.")
