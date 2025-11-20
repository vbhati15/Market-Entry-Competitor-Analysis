import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns

DATA_PATH = 'data_sample.csv'
OUT_DIR = 'outputs'
os.makedirs(OUT_DIR, exist_ok=True)

df = pd.read_csv(DATA_PATH)
print("Loaded data shape:", df.shape)
print(df.head())

# TAM / SAM / SOM calculation
df['tampotential'] = df['estimated_customers'] * df['avg_price_per_customer']
tam = df['tampotential'].sum()

def sam_fraction(row):
    if row['segment'] == 'Consumer': return 0.20
    if row['segment'] == 'SMB': return 0.15
    if row['segment'] == 'Enterprise': return 0.05

df['sam'] = df['tampotential'] * df.apply(sam_fraction, axis=1)
sam = df['sam'].sum()

df['som'] = df['sam'] * 0.10
som = df['som'].sum()

# Save TAM/SAM/SOM
tam_sam_som = pd.DataFrame({
    'metric': ['TAM', 'SAM', 'SOM'],
    'value': [tam, sam, som]
})
tam_sam_som.to_csv(os.path.join(OUT_DIR, 'tam_sam_som.csv'), index=False)

# Competitor matrix
comp_df = df[['segment', 'city', 'competitor_primary', 'competitor_price', 'competitor_feature_score']]
comp_df.to_csv(os.path.join(OUT_DIR, 'competitor_matrix.csv'), index=False)

# Plot: competitor pricing
plt.figure(figsize=(8,5))
sns.barplot(data=df, x='segment', y='competitor_price')
plt.title('Competitor Price by Segment')
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, 'competitor_pricing.png'))
plt.close()

# Gap analysis
df['price_gap'] = df['competitor_price'] - df['avg_price_per_customer']
gap = df.groupby('segment')['price_gap'].mean().reset_index()
gap.to_csv(os.path.join(OUT_DIR, 'gap_analysis.csv'), index=False)

plt.figure(figsize=(7,4))
sns.barplot(data=gap, x='segment', y='price_gap')
plt.title('Price Gap vs Competitors')
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, 'gap_plot.png'))
plt.close()

print("Analysis complete. Check the outputs/ folder.")
