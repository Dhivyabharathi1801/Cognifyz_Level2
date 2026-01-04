import pandas as pd

df = pd.read_csv("data/Dataset.csv")

# Restaurant chains (more than 1 outlet)
chains = df['Restaurant Name'].value_counts()
chains = chains[chains > 1]

# Ratings & votes of chains
chain_analysis = df[df['Restaurant Name'].isin(chains.index)] \
    .groupby('Restaurant Name')[['Aggregate rating', 'Votes']] \
    .mean() \
    .sort_values(by='Aggregate rating', ascending=False)

print("Restaurant Chains Found:")
print(chain_analysis.head(10))
