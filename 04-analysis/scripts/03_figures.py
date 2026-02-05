#!/usr/bin/env python3
"""
Script 3: Figures
=================
Dietary Nutrient Intake and Sleep Duration: NHANES 2013-2018

Generates:
  1. Forest plot: Model 3 ORs for Short sleep (all 15 nutrients)
  2. Forest plot: Model 3 ORs for Long sleep (all 15 nutrients)
  3. Combined forest plot (Short + Long side by side)
  4. Bar chart: mean nutrient density by sleep category
  5. Nutrient correlation heatmap
"""

import os
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns

warnings.filterwarnings('ignore')

# ─── Paths ────────────────────────────────────────────────────────────────────
STUDY_DIR = '/study'
SCRIPTS_DIR = os.path.join(STUDY_DIR, '04-analysis', 'scripts')
OUT_TABLES = os.path.join(STUDY_DIR, '04-analysis', 'outputs', 'tables')
OUT_FIGS = os.path.join(STUDY_DIR, '04-analysis', 'outputs', 'figures')
os.makedirs(OUT_FIGS, exist_ok=True)

print("=" * 70)
print("SCRIPT 3: Figure Generation")
print("=" * 70)

# ─── Load Data ────────────────────────────────────────────────────────────────
print("\n[1/5] Loading data...")
df = pd.read_csv(os.path.join(SCRIPTS_DIR, 'analytic_data.csv'))
results = pd.read_csv(os.path.join(OUT_TABLES, 'regression_results_all.csv'))
print(f"  Analytic sample: N = {len(df):,}")
print(f"  Regression results: {len(results)} rows")

# Nutrient display order and labels
NUTRIENTS_ORDER = [
    ('DR1TKCAL', 'Total Energy'),
    ('PROT_density', 'Protein'),
    ('CARB_density', 'Carbohydrates'),
    ('SUGR_density', 'Total Sugars'),
    ('FIBE_density', 'Dietary Fiber'),
    ('TFAT_density', 'Total Fat'),
    ('SFAT_density', 'Saturated Fat'),
    ('DR1TCAFF', 'Caffeine'),
    ('VD_density', 'Vitamin D'),
    ('MAGN_density', 'Magnesium'),
    ('VB6_density', 'Vitamin B6'),
    ('VB12_density', 'Vitamin B12'),
    ('IRON_density', 'Iron'),
    ('CALC_density', 'Calcium'),
    ('ZINC_density', 'Zinc'),
]

# ─── Figure 1: Combined Forest Plot ──────────────────────────────────────────
print("\n[2/5] Generating forest plots...")

fig, axes = plt.subplots(1, 2, figsize=(14, 8), sharey=True)

for ax_idx, (comp, title) in enumerate([
    ('Short vs Recommended', 'Short Sleep (<7h) vs. Recommended'),
    ('Long vs Recommended', 'Long Sleep (>9h) vs. Recommended'),
]):
    ax = axes[ax_idx]
    
    m3 = results[(results['Model'] == 'Model 3') & (results['Comparison'] == comp)].copy()
    
    # Merge with nutrient order
    plot_data = []
    for i, (nvar, nlabel) in enumerate(reversed(NUTRIENTS_ORDER)):
        row = m3[m3['Nutrient_var'] == nvar]
        if len(row) == 0:
            continue
        row = row.iloc[0]
        plot_data.append({
            'label': nlabel,
            'OR': row['OR'],
            'CI_lower': row['CI_lower'],
            'CI_upper': row['CI_upper'],
            'p_value': row['p_value'],
            'q_value': row['q_value'],
            'y': i,
        })
    
    pdf = pd.DataFrame(plot_data)
    
    # Reference line at OR=1
    ax.axvline(x=1, color='gray', linestyle='--', linewidth=1, alpha=0.7)
    
    # Plot points and CIs
    for _, r in pdf.iterrows():
        color = '#E74C3C' if r['q_value'] < 0.05 else ('#F39C12' if r['p_value'] < 0.05 else '#3498DB')
        marker = 'D' if r['q_value'] < 0.05 else ('s' if r['p_value'] < 0.05 else 'o')
        
        ax.errorbar(r['OR'], r['y'], 
                    xerr=[[r['OR'] - r['CI_lower']], [r['CI_upper'] - r['OR']]],
                    fmt=marker, color=color, markersize=7, capsize=4, 
                    capthick=1.5, linewidth=1.5, markeredgecolor='white',
                    markeredgewidth=0.5)
    
    ax.set_yticks(pdf['y'])
    ax.set_yticklabels(pdf['label'], fontsize=10)
    ax.set_xlabel('Odds Ratio (95% CI) per SD increase', fontsize=11)
    ax.set_title(title, fontsize=12, fontweight='bold')
    
    # Set x limits with some padding
    all_ci_lower = pdf['CI_lower'].min()
    all_ci_upper = pdf['CI_upper'].max()
    margin = (all_ci_upper - all_ci_lower) * 0.15
    ax.set_xlim(max(0.3, all_ci_lower - margin), min(2.0, all_ci_upper + margin))
    
    ax.grid(axis='x', alpha=0.3)

# Legend
legend_elements = [
    mpatches.Patch(facecolor='#E74C3C', label='FDR significant (q < 0.05)'),
    mpatches.Patch(facecolor='#F39C12', label='Nominally significant (p < 0.05)'),
    mpatches.Patch(facecolor='#3498DB', label='Not significant'),
]
fig.legend(handles=legend_elements, loc='lower center', ncol=3, fontsize=10,
           bbox_to_anchor=(0.5, -0.02))

fig.suptitle('Figure 2: Forest Plot of Nutrient Associations with Sleep Duration\n(Model 3: Fully Adjusted, NHANES 2013-2018)',
             fontsize=13, fontweight='bold', y=1.02)
plt.tight_layout()
fig.savefig(os.path.join(OUT_FIGS, 'forest_combined.png'), dpi=300, bbox_inches='tight')
plt.close()

# Also save individual forest plots
for comp, fname, title in [
    ('Short vs Recommended', 'forest_short_sleep.png', 'Short Sleep (<7h) vs. Recommended (7-9h)'),
    ('Long vs Recommended', 'forest_long_sleep.png', 'Long Sleep (>9h) vs. Recommended (7-9h)'),
]:
    fig, ax = plt.subplots(figsize=(8, 8))
    m3 = results[(results['Model'] == 'Model 3') & (results['Comparison'] == comp)].copy()
    
    plot_data = []
    for i, (nvar, nlabel) in enumerate(reversed(NUTRIENTS_ORDER)):
        row = m3[m3['Nutrient_var'] == nvar]
        if len(row) == 0:
            continue
        row = row.iloc[0]
        plot_data.append({
            'label': nlabel,
            'OR': row['OR'],
            'CI_lower': row['CI_lower'],
            'CI_upper': row['CI_upper'],
            'p_value': row['p_value'],
            'q_value': row['q_value'],
            'y': i,
        })
    
    pdf = pd.DataFrame(plot_data)
    ax.axvline(x=1, color='gray', linestyle='--', linewidth=1, alpha=0.7)
    
    for _, r in pdf.iterrows():
        color = '#E74C3C' if r['q_value'] < 0.05 else ('#F39C12' if r['p_value'] < 0.05 else '#3498DB')
        marker = 'D' if r['q_value'] < 0.05 else ('s' if r['p_value'] < 0.05 else 'o')
        
        ax.errorbar(r['OR'], r['y'],
                    xerr=[[r['OR'] - r['CI_lower']], [r['CI_upper'] - r['OR']]],
                    fmt=marker, color=color, markersize=8, capsize=4,
                    capthick=1.5, linewidth=1.5, markeredgecolor='white',
                    markeredgewidth=0.5)
        
        # Add OR text
        ax.text(r['CI_upper'] + 0.02, r['y'], 
                f"{r['OR']:.2f}", fontsize=8, va='center', color=color)
    
    ax.set_yticks(pdf['y'])
    ax.set_yticklabels(pdf['label'], fontsize=10)
    ax.set_xlabel('Odds Ratio (95% CI) per SD increase', fontsize=11)
    ax.set_title(f'{title}\n(Model 3: Fully Adjusted)', fontsize=12, fontweight='bold')
    
    all_ci_lower = pdf['CI_lower'].min()
    all_ci_upper = pdf['CI_upper'].max()
    margin = (all_ci_upper - all_ci_lower) * 0.2
    ax.set_xlim(max(0.2, all_ci_lower - margin), min(2.5, all_ci_upper + margin))
    ax.grid(axis='x', alpha=0.3)
    
    legend_elements = [
        mpatches.Patch(facecolor='#E74C3C', label='FDR q < 0.05'),
        mpatches.Patch(facecolor='#F39C12', label='p < 0.05 (not FDR)'),
        mpatches.Patch(facecolor='#3498DB', label='Not significant'),
    ]
    ax.legend(handles=legend_elements, loc='lower right', fontsize=9)
    
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_FIGS, fname), dpi=300, bbox_inches='tight')
    plt.close()

print("  Forest plots saved.")

# ─── Figure 3: Bar Chart — Mean Nutrient Density by Sleep Category ────────────
print("\n[3/5] Generating nutrient intake bar charts...")

density_vars = [
    ('PROT_density', 'Protein\n(g/1000 kcal)'),
    ('CARB_density', 'Carbs\n(g/1000 kcal)'),
    ('SUGR_density', 'Sugars\n(g/1000 kcal)'),
    ('FIBE_density', 'Fiber\n(g/1000 kcal)'),
    ('TFAT_density', 'Total Fat\n(g/1000 kcal)'),
    ('SFAT_density', 'Sat. Fat\n(g/1000 kcal)'),
    ('VD_density', 'Vit D\n(mcg/1000 kcal)'),
    ('MAGN_density', 'Magnesium\n(mg/1000 kcal)'),
    ('VB6_density', 'Vit B6\n(mg/1000 kcal)'),
    ('VB12_density', 'Vit B12\n(mcg/1000 kcal)'),
    ('IRON_density', 'Iron\n(mg/1000 kcal)'),
    ('CALC_density', 'Calcium\n(mg/1000 kcal)'),
    ('ZINC_density', 'Zinc\n(mg/1000 kcal)'),
]

sleep_cats = ['Short (<7h)', 'Recommended (7-9h)', 'Long (>9h)']
colors = ['#E74C3C', '#2ECC71', '#3498DB']

# Split into two panels for better readability (macros + micros)
macro_vars = density_vars[:6]
micro_vars = density_vars[6:]

fig, axes = plt.subplots(2, 1, figsize=(14, 10))

for ax, vars_subset, panel_title in [
    (axes[0], macro_vars, 'Macronutrient Densities'),
    (axes[1], micro_vars, 'Micronutrient Densities'),
]:
    n_vars = len(vars_subset)
    x = np.arange(n_vars)
    width = 0.25
    
    for j, (cat, color) in enumerate(zip(sleep_cats, colors)):
        cat_df = df[df['sleep_cat'] == cat]
        w = cat_df['WTMEC6YR']
        
        means = []
        ses = []
        for var, label in vars_subset:
            vals = cat_df[var]
            mask = vals.notna() & w.notna() & (w > 0)
            v = vals[mask].values
            wt = w[mask].values
            wm = np.average(v, weights=wt)
            wvar = np.average((v - wm)**2, weights=wt)
            se = np.sqrt(wvar / len(v))
            means.append(wm)
            ses.append(se)
        
        offset = (j - 1) * width
        bars = ax.bar(x + offset, means, width, yerr=ses, 
                      label=cat, color=color, alpha=0.8,
                      capsize=3, error_kw={'linewidth': 1})
    
    ax.set_xticks(x)
    ax.set_xticklabels([l for _, l in vars_subset], fontsize=9)
    ax.set_ylabel('Weighted Mean (SE)', fontsize=10)
    ax.set_title(panel_title, fontsize=12, fontweight='bold')
    ax.legend(fontsize=9)
    ax.grid(axis='y', alpha=0.3)

fig.suptitle('Figure 3: Mean Nutrient Density by Sleep Duration Category\n(NHANES 2013-2018, Survey-Weighted)',
             fontsize=13, fontweight='bold')
plt.tight_layout()
fig.savefig(os.path.join(OUT_FIGS, 'nutrient_intake_by_sleep.png'), dpi=300, bbox_inches='tight')
plt.close()
print("  Bar chart saved.")

# ─── Figure 4: Caffeine and Energy bar chart ─────────────────────────────────
print("\n[4/5] Generating caffeine/energy bar chart...")

fig, axes = plt.subplots(1, 2, figsize=(10, 5))

for ax, var, label, unit in [
    (axes[0], 'DR1TCAFF', 'Caffeine Intake', 'mg'),
    (axes[1], 'DR1TKCAL', 'Total Energy Intake', 'kcal'),
]:
    means = []
    ses = []
    for cat in sleep_cats:
        cat_df = df[df['sleep_cat'] == cat]
        w = cat_df['WTMEC6YR']
        vals = cat_df[var]
        mask = vals.notna() & w.notna() & (w > 0)
        v = vals[mask].values
        wt = w[mask].values
        wm = np.average(v, weights=wt)
        wvar = np.average((v - wm)**2, weights=wt)
        se = np.sqrt(wvar / len(v))
        means.append(wm)
        ses.append(se)
    
    bars = ax.bar(range(3), means, yerr=ses, color=colors, alpha=0.8, capsize=5)
    ax.set_xticks(range(3))
    ax.set_xticklabels(sleep_cats, fontsize=9)
    ax.set_ylabel(f'{label} ({unit})', fontsize=10)
    ax.set_title(label, fontsize=12, fontweight='bold')
    ax.grid(axis='y', alpha=0.3)
    
    # Add value labels on bars
    for bar, mean, se in zip(bars, means, ses):
        ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + se + 0.5,
                f'{mean:.1f}', ha='center', va='bottom', fontsize=9)

plt.tight_layout()
fig.savefig(os.path.join(OUT_FIGS, 'caffeine_energy_by_sleep.png'), dpi=300, bbox_inches='tight')
plt.close()

# ─── Figure 5: Correlation Heatmap ───────────────────────────────────────────
print("\n[5/5] Generating correlation heatmap...")

density_cols = [v for v, _ in density_vars]
density_labels_short = [l.split('\n')[0] for _, l in density_vars]

# Add caffeine and energy
all_corr_cols = density_cols + ['DR1TCAFF', 'DR1TKCAL']
all_corr_labels = density_labels_short + ['Caffeine', 'Total Energy']

# Compute weighted Pearson correlations
def weighted_corr(df, cols, weight_col):
    """Compute weighted correlation matrix."""
    w = df[weight_col].values
    data = df[cols].values
    n = len(cols)
    
    # Weighted means
    wmeans = np.average(data, weights=w, axis=0)
    
    # Weighted covariance matrix
    centered = data - wmeans
    wcov = np.zeros((n, n))
    for i in range(n):
        for j in range(i, n):
            wcov[i, j] = np.average(centered[:, i] * centered[:, j], weights=w)
            wcov[j, i] = wcov[i, j]
    
    # Correlation from covariance
    stds = np.sqrt(np.diag(wcov))
    corr = wcov / np.outer(stds, stds)
    np.fill_diagonal(corr, 1.0)
    
    return pd.DataFrame(corr, index=cols, columns=cols)

corr_matrix = weighted_corr(df, all_corr_cols, 'WTMEC6YR')
corr_matrix.index = all_corr_labels
corr_matrix.columns = all_corr_labels

fig, ax = plt.subplots(figsize=(12, 10))

mask = np.triu(np.ones_like(corr_matrix, dtype=bool), k=1)

sns.heatmap(corr_matrix, 
            mask=mask,
            annot=True, fmt='.2f', 
            cmap='RdBu_r', center=0,
            vmin=-1, vmax=1,
            square=True,
            linewidths=0.5,
            cbar_kws={'label': 'Pearson Correlation (Weighted)', 'shrink': 0.8},
            ax=ax,
            annot_kws={'fontsize': 8})

ax.set_title('Figure 4: Survey-Weighted Correlation Matrix of Nutrient Variables\n(NHANES 2013-2018)',
             fontsize=13, fontweight='bold')
plt.xticks(rotation=45, ha='right', fontsize=9)
plt.yticks(rotation=0, fontsize=9)
plt.tight_layout()
fig.savefig(os.path.join(OUT_FIGS, 'nutrient_correlation_heatmap.png'), dpi=300, bbox_inches='tight')
plt.close()

# Flag high correlations
print("\n  Nutrient pairs with |r| > 0.70:")
for i in range(len(all_corr_cols)):
    for j in range(i+1, len(all_corr_cols)):
        r = corr_matrix.iloc[i, j]
        if abs(r) > 0.70:
            print(f"    {all_corr_labels[i]} & {all_corr_labels[j]}: r = {r:.3f}")

print(f"\nOutput files:")
for f in ['forest_combined.png', 'forest_short_sleep.png', 'forest_long_sleep.png',
          'nutrient_intake_by_sleep.png', 'caffeine_energy_by_sleep.png',
          'nutrient_correlation_heatmap.png']:
    print(f"  {os.path.join(OUT_FIGS, f)}")
print("\nScript 3 complete.")
