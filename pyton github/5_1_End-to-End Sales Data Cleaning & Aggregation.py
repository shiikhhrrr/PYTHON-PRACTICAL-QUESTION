
import pandas as pd
import numpy as np

data = [
    [1001, "2026-01-01", "North", "Electronics", "Mouse", 2, 500],
    [1002, "2026-01-02", "South", "Stationery", "Pen", 10, 20],
    [1003, "2026-01-03", "East", "Electronics", "Keyboard", 1, 900],
    [1004, "2026-01-04", "West", "Furniture", "Chair", 2, 2500],
    [1005, "2026-01-05", "North", "Stationery", "Notebook", 5, 60],
    [1006, "2026-01-06", "South", "Electronics", "Monitor", 1, 7000],
    [1007, "2026-01-07", "East", "Furniture", "Desk", 1, 5000],
    [1008, "2026-01-08", "West", "Stationery", "Marker", 4, 35],
    [1009, "2026-01-09", "North", "Electronics", "USB", 3, 450],
    [1010, "2026-01-10", "South", "Furniture", "Chair", 1, 2500],
    [1011, "2026-01-11", "East", "Stationery", "File", 6, 40],
    [1012, "2026-01-12", "West", "Electronics", "Mouse", 2, 500],
    [1013, "2026-01-13", "North", "Furniture", "Table", 1, 4000],
    [1014, "2026-01-14", "South", "Stationery", "Pen", 8, 20],
    [1015, "2026-01-15", "East", "Electronics", "Keyboard", 2, 900]
]

columns = [
    "Order_ID", "Date", "Region", "Category",
    "Product", "Units_Sold", "Unit_Price"
]

df = pd.DataFrame(data, columns=columns)

df.loc[2, "Units_Sold"] = np.nan
df.loc[6, "Unit_Price"] = np.nan

df = pd.concat([df, df.iloc[[0, 3]]], ignore_index=True)

print("Original Data:")
print(df)

df = df.drop_duplicates().copy()

df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

df["Date"] = pd.to_datetime(df["Date"])

units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\nCleaned Data:")
print(df)

print("\nUsing LOC:")
print(df.loc[:4, ["Order_ID", "Total_Sales"]])

print("\nUsing ILOC:")
print(df.iloc[:5, :])

print("\nRegion Summary:")
print(
    df.groupby("Region")["Total_Sales"]
    .agg(["sum", "mean", "count"])
)

print("\nCategory Summary:")
print(
    df.groupby("Category")["Total_Sales"]
    .agg(["sum", "mean", "count"])
)

print("\nStatistical Description:")
print(df.describe(include="all"))

df.to_csv("cleaned_sales.csv", index=False)

print("CSV file created successfully")
