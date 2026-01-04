import pandas as pd

df = pd.read_csv("data/Dataset.csv")

# Count cuisine combinations
cuisine_combo = df['Cuisines'].dropna().value_counts().head(10)

# Average rating per cuisine combination
avg_rating_combo = df.groupby('Cuisines')['Aggregate rating'].mean().sort_values(ascending=False).head(10)

print("Top Cuisine Combinations:")
print(cuisine_combo)

print("\nCuisine Combinations with Highest Ratings:")
print(avg_rating_combo)
