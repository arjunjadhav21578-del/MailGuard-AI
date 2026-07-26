import pandas as pd

df = pd.read_csv("dataset/phishing_email.csv")   # Change filename if needed

print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())