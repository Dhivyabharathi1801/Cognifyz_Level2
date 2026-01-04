import pandas as pd

df = pd.read_csv("data/Dataset.csv")

# Highest and lowest votes
highest_votes = df.loc[df['Votes'].idxmax()]
lowest_votes = df.loc[df['Votes'].idxmin()]

print("Restaurant with Highest Votes:")
print(highest_votes[['Restaurant Name', 'Votes', 'Aggregate rating']])

print("\nRestaurant with Lowest Votes:")
print(lowest_votes[['Restaurant Name', 'Votes', 'Aggregate rating']])

# Correlation
correlation = df['Votes'].corr(df['Aggregate rating'])
print("\nCorrelation between Votes and Rating:", round(correlation, 2))
