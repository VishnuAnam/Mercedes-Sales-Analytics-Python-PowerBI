from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
sales = pd.read_csv(folder / "Mercedes_sales_data.csv")
original_rows = len(sales)

sales["Date"] = pd.to_datetime(sales["Date"], errors="coerce")
sales["Units_Sold"] = pd.to_numeric(sales["Units_Sold"], errors="coerce")
sales["Price_USD"] = pd.to_numeric(sales["Price_USD"], errors="coerce")
sales = sales.dropna(subset=["Date", "Model", "Region", "Units_Sold", "Price_USD"])
sales = sales[(sales["Units_Sold"] > 0) & (sales["Price_USD"] > 0)].copy()

if sales.empty:
    raise ValueError("No valid sales records found.")

sales["Revenue"] = sales["Units_Sold"] * sales["Price_USD"]
sales["Month"] = sales["Date"].dt.to_period("M").astype(str)

total_units = sales["Units_Sold"].sum()
total_revenue = sales["Revenue"].sum()
average_price = total_revenue / total_units

model_sales = sales.groupby("Model").agg(
    Units_Sold=("Units_Sold", "sum"),
    Revenue=("Revenue", "sum")
).sort_values("Units_Sold", ascending=False)
model_sales["Revenue_Share_Percent"] = (model_sales["Revenue"] / total_revenue * 100).round(2)

region_sales = sales.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
country_sales = sales.groupby("Country")["Units_Sold"].sum().sort_values(ascending=False)
color_sales = sales.groupby("Color")["Units_Sold"].sum().sort_values(ascending=False)
fuel_sales = sales.groupby("Fuel_Type")["Units_Sold"].sum().sort_values(ascending=False)
customer_sales = sales.groupby("Customer_Type")["Units_Sold"].sum()
monthly_sales = sales.groupby("Month")["Revenue"].sum().sort_index()

print("MERCEDES SALES ANALYSIS")
print("Original records:", original_rows)
print("Valid records:", len(sales))
print("Removed records:", original_rows - len(sales))
print(f"Total units sold: {total_units:,.0f}")
print(f"Total revenue: ${total_revenue:,.2f}")
print(f"Average selling price: ${average_price:,.2f}")
print("Best-selling model:", model_sales["Units_Sold"].idxmax())
print("Highest revenue model:", model_sales["Revenue"].idxmax())
print("Highest revenue region:", region_sales.idxmax())
print("Best revenue month:", monthly_sales.idxmax())

print("\nModel performance:\n", model_sales)
print("\nRegional revenue:\n", region_sales)
print("\nTop five countries:\n", country_sales.head(5))
print("\nColor preferences:\n", color_sales)
print("\nFuel preferences:\n", fuel_sales)
print("\nCustomer type analysis:\n", customer_sales)

output = folder / "python_results"
output.mkdir(exist_ok=True)
sales.to_csv(output / "cleaned_sales.csv", index=False)
model_sales.to_csv(output / "model_performance.csv")
region_sales.to_csv(output / "regional_revenue.csv")
monthly_sales.to_csv(output / "monthly_revenue.csv")

charts = [
    (model_sales["Units_Sold"], "bar", "Units Sold by Model", "Units sold", "model_sales.png"),
    (region_sales, "bar", "Revenue by Region", "Revenue (USD)", "region_revenue.png"),
    (monthly_sales, "line", "Monthly Revenue Trend", "Revenue (USD)", "monthly_revenue.png"),
    (color_sales, "bar", "Customer Color Preferences", "Units sold", "color_preferences.png")
]

for data, chart_type, title, ylabel, filename in charts:
    ax = data.plot(kind=chart_type, figsize=(10, 5), title=title)
    ax.set_ylabel(ylabel)
    ax.set_xlabel("")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(output / filename, dpi=150)
    plt.close()

print("\nReports and charts saved to:", output)
