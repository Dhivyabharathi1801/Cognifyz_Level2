import pandas as pd

df = pd.read_csv("data/Dataset.csv")

delivery_percentage = df['Has Online delivery'].value_counts(normalize=True) * 100
avg_rating = df.groupby('Has Online delivery')['Aggregate rating'].mean()

print("Online Delivery Percentage:")
print(delivery_percentage)

print("\nAverage Ratings Comparison:")
print(avg_rating)
