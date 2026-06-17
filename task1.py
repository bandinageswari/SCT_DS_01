import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("world_population.csv")

# Histogram
plt.figure(figsize=(10,5))
plt.hist(df["2022 Population"], bins=10)

plt.title("Distribution of 2022 Population")
plt.xlabel("2022 Population")
plt.ylabel("Number of Countries")

plt.savefig("output.png")
plt.show()