import pandas as pd
import numpy as np

data = {
    "Order_ID": range(1, 16),

    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East"
    ],

    "Category": [
        "Food", "Electronics", "Clothing", "Food", "Electronics",
        "Food", "Clothing", "Electronics", "Food", "Clothing",
        "Food", "Electronics", "Clothing", "Food", "Electronics"
    ],

    "Units_Sold": [
        3, 2, 4, 5, 1, 6, 2, 3, np.nan, 4,
        7, 2, 1, 3, 2
    ],

    "Unit_Price": [
        50, 450, 600, 130, 900, 45, 1000,
        450, 50, np.nan, 50, 900, 1000, 130, 450
    ]
}

df = pd.DataFrame(data)

df = pd.concat([df, df.iloc[[0, 1]]])

print("Original Data:")
print(df)

df = df.drop_duplicates()

df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned Data:")
print(df)

print("\nUsing LOC:")
print(df.loc[df["Region"] == "North"])

print("\nUsing ILOC:")
print(df.iloc[:5])

print("\nRegion Summary:")
print(df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

print("\nCategory Summary:")
print(df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

print("\nStatistics:")
print(df.describe())

df.to_csv("cleaned_sales.csv", index=False)
