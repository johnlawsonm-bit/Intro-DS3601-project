Avocado Price Analysis
DS3601 Introductory Data Analysis Project

Overview

This project analyzes avocado prices and sales data using the avocado dataset found on Kaggle

Dataset

The dataset has 14 fields and 18,249 records. Each record represents a weekly avocado sales for a region.

Important Variables included:

AveragePrice - Average price of an avocado
Total_Volume - Total number of avocados sold
Date - Week-ending date
type - Conventional or organic
year - Year of the observation
region - Region or market

The initial EDA through Claude Code found the following:

- The dataset contains 18,249 rows and 14 columns.
- There are no missing values.
- There are no duplicate rows.
- AveragePrice ranges from approximately $0.44 to $3.25.
- Organic avocados have a higher average price than conventional avocados.
- Average prices vary considerably by region.
- Total_Volume is highly right-skewed.
- AveragePrice and Total_Volume have a weak negative correlation.

Data Cleaning

The Date column was converted from text to a datetime format.

The Unnamed: 0 column was removed because it was an exported row index and was not useful for analysis.

The original CSV file was not modified.

STREAMLIT APPLICATION

The Streamlit application is contained in app.py.

The application includes:

1. Dataset overview
2. Summary statistics
3. Interactive avocado type and date filters
4. Average avocado price by type
5. Average avocado price over time
6. Top 10 regions by average avocado price
7. Avocado price versus total volume

Visualizations

1. Average Avocado Price by Type

This chart compares average prices for conventional and organic avocados.

2. Average Avocado Price Over Time

This line chart shows how average avocado prices changed over the period covered by the dataset.

3. Top 10 Regions by Average Avocado Price

This chart compares the regions with the highest average avocado prices.

4. Avocado Price vs. Total Volume

This scatterplot examines the relationship between avocado price and total sales volume. The total volume axis uses a logarithmic scale because the volume data is highly skewed.

TOOLS AND TECHNOLOGIES

Python
Pandas
NumPy
Matplotlib
Seaborn
Streamlit
uv
Git
GitHub

SCREENSHOTS

Screenshots of the running Streamlit application are included in the screenshots folder.

The screenshots include the visualizations and interactive filters.

PROJECT FILES

app.py - Streamlit application

data/avocado.csv - Dataset used for analysis

screenshots/ - Screenshots of the running application

README.txt - Project documentation

pyproject.toml - Python project configuration

uv.lock - Locked package versions







