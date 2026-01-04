import pandas as pd

df = pd.read_csv("data/Dataset.csv")

city_count = df['City'].value_counts()
avg_rating = df.groupby('City')['Aggregate rating'].mean()

print("City with highest restaurants:", city_count.idxmax())
print("\nAverage rating by city:")
print(avg_rating)
print("\nCity with highest average rating:", avg_rating.idxmax())
