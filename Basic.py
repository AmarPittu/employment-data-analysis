
import pandas as pd

# Load dataset
df = pd.read_csv("occupazione.csv")

# View data
print(df.head())

# Check columns
print(df.columns)

# Info
print(df.info())

import pandas as pd

# Load data
df = pd.read_csv("occupazione.csv")

# Rename column (for better readability)
df = df.rename(columns={'obs_value': 'employment_rate'})

# Check duplicates
df = df.drop_duplicates()

# Filter only useful data (optional but good)
df = df[df['year'] >= 2000]

# Save cleaned data
df.to_csv("cleaned_employment_data.csv", index=False)

print("✅ Cleaned data saved!")

df.to_csv("cleaned_employment_data.csv", index=False)