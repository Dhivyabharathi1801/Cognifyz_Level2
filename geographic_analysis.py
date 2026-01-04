import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/Dataset.csv")

plt.scatter(df['Longitude'], df['Latitude'], alpha=0.5)
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("Geographic Distribution of Restaurants")
plt.show()
