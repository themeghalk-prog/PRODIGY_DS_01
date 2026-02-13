import pandas as pd
import matplotlib.pyplot as plt

# Load Excel file
df = pd.read_excel("api prodigy refined.xlsx")

# Select population data of 2024
population_2024 = df[2024]

# Create histogram
plt.figure()
plt.hist(population_2024, bins=10)

# Labels and title
plt.xlabel("Population (2024)")
plt.ylabel("Number of Countries")
plt.title("Histogram of Country Population (2024)")

# Show plot
plt.tight_layout()
plt.show()
