import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Excel file
df = pd.read_excel("api prodigy refined.xlsx")

# Select top 20 countries based on 2024 population
top20 = (
    df[["Country Name", 2024]]
    .sort_values(by=2024, ascending=False)
    .head(20)["Country Name"]
)

# Filter data for top 20 countries
df_top20 = df[df["Country Name"].isin(top20)]

# Set country names as index
df_top20 = df_top20.set_index("Country Name")

# Plot heatmap
plt.figure(figsize=(14, 8))
sns.heatmap(df_top20, cmap="YlOrRd")

plt.title("Population Heatmap of Top 20 Countries (1960–2024)")
plt.xlabel("Year")
plt.ylabel("Country")

plt.tight_layout()
plt.show()
