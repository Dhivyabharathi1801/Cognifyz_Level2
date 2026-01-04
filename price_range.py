import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/Dataset.csv")

price_count = df['Price range'].value_counts().sort_index()
percentage = (price_count / price_count.sum()) * 100

plt.bar(price_count.index, price_count.values)
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")
plt.title("Price Range Distribution")
plt.show()

print(percentage)
