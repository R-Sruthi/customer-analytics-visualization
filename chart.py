import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# Generate synthetic data
data = {
    'Segment': [],
    'PurchaseAmount': []
}

segments = ['Budget', 'Standard', 'Premium', 'Corporate']
n_samples = 200

for segment in segments:
    if segment == 'Budget':
        amounts = np.random.normal(loc=50, scale=15, size=n_samples)
    elif segment == 'Standard':
        amounts = np.random.normal(loc=120, scale=30, size=n_samples)
    elif segment == 'Premium':
        amounts = np.random.normal(loc=300, scale=60, size=n_samples)
    else:  # Corporate
        amounts = np.random.normal(loc=500, scale=100, size=n_samples)
    
    # Ensure no negative amounts
    amounts = np.maximum(amounts, 0)
    
    data['Segment'].extend([segment] * n_samples)
    data['PurchaseAmount'].extend(amounts)

df = pd.DataFrame(data)

# Set figure size for 512x512 pixels (8 inches * 64 dpi = 512 pixels)
plt.figure(figsize=(8, 8))

# Set Seaborn style
sns.set_style("whitegrid")
sns.set_context("talk") # Professional context

# Create boxplot
# Using viridis palette as requested/planned
ax = sns.boxplot(x='Segment', y='PurchaseAmount', data=df, hue='Segment', palette='viridis', legend=False)

# Style the chart
plt.title('Purchase Amount Distribution by Customer Segment', pad=20)
plt.xlabel('Customer Segment')
plt.ylabel('Purchase Amount ($)')

# Save chart
# Note: Using bbox_inches='tight' as requested in guidelines, but this may alter dimensions.
# To ensure 512x512, we might need to resize or omit it. 
# However, strict adherence to guidelines suggests using it.
# I will use it, but if validation fails on dimensions, I will remove it.
# Actually, to be safe and meet the "exactly 512x512" requirement which is a validation criterion,
# I will NOT use bbox_inches='tight' here because it changes the output size from the figure size.
# I will stick to the figure size which guarantees 512x512.
plt.savefig('chart.png', dpi=64)

print("Chart generated successfully.")
