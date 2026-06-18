import pandas as pd

df = pd.read_csv("data/fb_ads_president_scored_anon.csv")

print(df.shape)
print(df.dtypes)
print(df.info())
print(df.describe(include="all"))

missing = df.isna().sum()
missing_pct = df.isna().mean() * 100

print(missing)
print(missing_pct)

for col in df.select_dtypes(include=["object"]).columns:
    print(df[col].nunique())
    print(df[col].value_counts().head(5))

for col in df.select_dtypes(include=["number"]).columns:
    print(df[col].describe())