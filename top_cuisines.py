import pandas as pd

df = pd.read_csv("data/Dataset.csv")

cuisines = df['Cuisines'].dropna().str.split(', ')
all_cuisines = cuisines.explode()

top3 = all_cuisines.value_counts().head(3)

result = pd.DataFrame({
    "Cuisine": top3.index,
    "Count": top3.values,
    "Percentage": (top3.values / len(df)) * 100
})

print(result)
