import pandas as pd

df = pd.read_csv("data/Dataset.csv")

# Convert Yes/No to numeric
df['Online_Delivery'] = df['Has Online delivery'].map({'Yes': 1, 'No': 0})
df['Table_Booking'] = df['Has Table booking'].map({'Yes': 1, 'No': 0})

# Group by price range
service_analysis = df.groupby('Price range')[['Online_Delivery', 'Table_Booking']].mean()

print("Service Availability by Price Range:")
print(service_analysis)
