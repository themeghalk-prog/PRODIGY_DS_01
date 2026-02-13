import pandas as pd
import matplotlib.pyplot as plt
file_path = "api prodigy refined.xlsx"
df= pd.read_excel(file_path)
population_2024 = df[["Country Name", 2024]]
population_2024 =population_2024.sort_values(by=2024, ascending =False)
top_20 =population_2024.head(20)
plt.figure()
plt.bar(top_20["Country Name"], top_20[2024])
plt.xlabel("Country")
plt.ylabel("Population (2024)")
plt.title("top 20 countries by population (2024)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()