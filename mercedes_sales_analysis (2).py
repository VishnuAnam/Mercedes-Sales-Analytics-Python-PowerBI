import pandas as pd

sales = pd.read_csv("Mercedes_sales_data.csv")
sales = sales.dropna(subset=["Model", "Region", "Units_Sold", "Price_USD"])

sales["Revenue"] = sales["Units_Sold"] * sales["Price_USD"]

print("Total units sold:", sales["Units_Sold"].sum())
print("Total revenue: $", sales["Revenue"].sum())

model_sales = sales.groupby("Model")["Units_Sold"].sum().sort_values(ascending=False)
print("\nUnits sold by model:")
print(model_sales)

regional_revenue = sales.groupby("Region")["Revenue"].sum()
print("\nRevenue by region (USD):")
print(regional_revenue)

print("\nBest-selling model:", model_sales.idxmax())
