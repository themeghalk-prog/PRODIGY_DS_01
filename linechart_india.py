import pandas as pd
import matplotlib.pyplot as plt

# Load Excel file
df = pd.read_excel("api prodigy refined.xlsx")

# Select India row
india_data = df[df["Country Name"] == "India"]

# Extract years and population values
years = india_data.columns[1:]   # from 1960 to 2024
population = india_data.iloc[0, 1:]

# Plot line chart
plt.figure()
plt.plot(years, population)

# Labels and title
plt.xlabel("Year")
plt.ylabel("Population")
plt.title("Population Growth of India (1960–2024)")

# Rotate x-axis labels for readability
plt.xticks(rotation=45)

# Show plot
plt.tight_layout()
plt.show()
