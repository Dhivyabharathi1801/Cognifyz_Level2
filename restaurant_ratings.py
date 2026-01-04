import pandas as pd

df = pd.read_csv("data/Dataset.csv")

# Rating distribution
rating_distribution = df['Aggregate rating'].value_counts().sort_index()

# Most common rating
most_common_rating = rating_distribution.idxmax()

# Average votes
average_votes = df['Votes'].mean()

print("Rating Distribution:")
print(rating_distribution)
print("\nMost Common Rating:", most_common_rating)
print("Average Number of Votes:", round(average_votes, 2))
