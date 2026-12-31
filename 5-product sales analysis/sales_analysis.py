import pandas as pd

data = {
    "Product": ["Laptop", "Mouse", "Keyboard", "Phone", "Chair", "Mouse", "Notebook", "Pen", "Chair", "Bag"],
    "Category": ["Electronics", "Electronics", "Electronics", "Electronics", "Furniture",
                 "Electronics", "Stationery", "Stationery", "Furniture", "Accessories"],
    "Price": [55000, 500, 1200, 25000, 3500, 500, 50, None, 3500, 1500],
    "Units Sold": [10, 50, 30, 15, 20, 50, 100, 200, 20, None],
}
df = pd.DataFrame(data)
print(df.head())
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

df = df.dropna().drop_duplicates().copy()
df["Revenue"] = df["Price"] * df["Units Sold"]
print(df)
df.to_csv("cleaned_sales.csv", index=False)
