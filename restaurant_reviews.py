import pandas as pd
from collections import Counter
import re

df = pd.read_csv("data/Dataset.csv")

# Remove missing reviews
df = df.dropna(subset=['Reviews'])

# Clean text
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text

df['clean_reviews'] = df['Reviews'].apply(clean_text)

# Word frequency
all_words = " ".join(df['clean_reviews']).split()
word_freq = Counter(all_words)

print("Most common words in reviews:")
print(word_freq.most_common(10))

# Review length
df['review_length'] = df['clean_reviews'].apply(lambda x: len(x.split()))
print("\nAverage Review Length:", df['review_length'].mean())

# Relationship with rating
print("\nAverage Review Length by Rating:")
print(df.groupby('Aggregate rating')['review_length'].mean())
