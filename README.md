# Mercedes-Benz Sales Analytics | Python & Power BI

An automotive sales analytics portfolio project combining automated Python reporting with an interactive, model-specific Power BI dashboard.

The project analyzes **5,000 synthetic sales records** from 2023–2024 across four Mercedes-Benz models: CLS 63, SLS AMG, AMG GT 63 and AMG G 63. The goal is to demonstrate how raw CSV data can be transformed into useful business insights through data cleaning, aggregation, visualization and reporting.

> The data is synthetic and is used for educational purposes. This project is not affiliated with Mercedes-Benz and does not represent official company sales figures.

## Project workflow

```text
Mercedes_sales_data.csv
        |
        +-- Python (Pandas)
        |     Data cleaning -> KPI calculations -> grouped analysis
        |     -> CSV reports and Matplotlib charts
        |
        +-- Power BI Desktop
              DAX measures -> model-specific interactive dashboard pages
```

The Python script and Power BI report use the same source dataset. Generated Python reports can be imported into Power BI separately; the existing PBIX does not refresh automatically when the script runs.

## Python implementation

The [Python solution](mercedes_sales_analysis.py) automates the following tasks:

- Loads the CSV dataset using Pandas.
- Converts dates, quantities and prices into suitable data types.
- Removes records with missing essential fields or non-positive quantities and prices.
- Calculates revenue, total units sold, weighted average selling price and model revenue share.
- Compares vehicle models, regions, countries, colours, fuel types and customer categories.
- Calculates monthly revenue trends and identifies the highest-performing month.
- Generates four CSV reports and four charts using Pandas and Matplotlib.

## Dataset

| Column | Description |
| --- | --- |
| Date | Sales record date |
| Model | Mercedes-Benz vehicle model |
| Region, Country | Geographic market |
| Dealer | Dealer name in the dataset |
| Units_Sold | Number of vehicles in the sales record |
| Price_USD | Price per vehicle in US dollars |
| Revenue | Record revenue, recalculated by the script |
| Customer_Type | New or returning customer category |
| Segment | Sedan, SUV or supercar |
| Fuel_Type, Color | Vehicle fuel and colour categories |

## Analysis results

The uploaded Python script was executed against the complete repository CSV using Pandas 2.2.3 and Matplotlib 3.10.8. All 5,000 records passed the script's filters, and all eight output files were generated successfully.

| KPI | Result |
| --- | ---: |
| Sales records processed | 5,000 |
| Vehicles sold | 14,907 |
| Total revenue | $2,764,771,944 |
| Weighted average selling price | $185,468.03 |
| Top model by units sold | AMG GT 63 |
| Top model by revenue | SLS AMG |
| Highest revenue region | Asia |
| Highest revenue month | March 2024 |

### Performance by model

| Model | Units sold | Revenue (USD) | Revenue share |
| --- | ---: | ---: | ---: |
| AMG GT 63 | 3,801 | $686,695,724 | 24.84% |
| CLS 63 | 3,765 | $358,422,337 | 12.96% |
| AMG G 63 | 3,672 | $767,786,736 | 27.77% |
| SLS AMG | 3,669 | $951,867,147 | 34.43% |

AMG GT 63 leads in sales volume, but SLS AMG generates the highest revenue. Asia and Europe contribute nearly equal revenue. Petrol accounts for 12,683 vehicles and hybrid for 2,224 vehicles in this dataset.

## Power BI dashboard

The report contains four model-specific pages with page-level filters, KPI cards, regional sales visualizations, colour preferences and country-level sales distribution. The dashboard uses a consistent dark visual theme.

### CLS 63

![CLS 63 sedan dashboard](cls63.png)

### SLS AMG

![SLS AMG supercar dashboard](sls_amg.png)

### AMG GT 63

![AMG GT 63 luxury sedan dashboard](amg_gt63.png)

### AMG G 63

![AMG G 63 SUV dashboard](amg_g63.png)

## Repository structure

```text
Mercedes-Sales-Analytics-Python-PowerBI/
├── mercedes_sales_analysis.py
├── requirements.txt
├── Mercedes_sales_data.csv
├── Mercedes Sales Dashboard.pbix
├── cls63.png
├── sls_amg.png
├── amg_gt63.png
├── amg_g63.png
└── README.md
```

## How to run

Download or clone this repository and open a terminal in its root folder.

```bash
python -m pip install -r requirements.txt
python mercedes_sales_analysis.py
```

Using a project-specific virtual environment is recommended to avoid changing dependencies in other Python projects.

The program prints its sales summary and creates the following files in `python_results/`:

| Output | Purpose |
| --- | --- |
| cleaned_sales.csv | Filtered records with recalculated revenue and month |
| model_performance.csv | Model-wise units, revenue and revenue share |
| regional_revenue.csv | Revenue grouped by region |
| monthly_revenue.csv | Monthly revenue totals |
| model_sales.png | Model sales bar chart |
| region_revenue.png | Regional revenue bar chart |
| monthly_revenue.png | Monthly revenue line chart |
| color_preferences.png | Colour preference bar chart |

For the interactive dashboard, open `Mercedes Sales Dashboard.pbix` in Power BI Desktop. Navigate between the four model pages and interact with the visuals.

## Technologies

- Python, Pandas, Matplotlib and Pathlib
- Power BI Desktop and DAX
- CSV data processing, exploratory data analysis and visualization

## Limitations

The project performs descriptive analytics, not demand forecasting or machine learning. The script does not automatically detect duplicates or validate every categorical field. The dataset does not include costs, so revenue should not be interpreted as profit. Generated reports are not linked automatically to the existing Power BI report.

## Author

Vishnu A Nambiar

Personal portfolio project; the Python reporting extension was prepared with AI-assisted coding support.
