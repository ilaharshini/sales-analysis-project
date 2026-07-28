# Sales Data Analysis using Python

## Project Overview

This project analyzes a retail sales dataset using Python. The objective is to clean the data, perform exploratory data analysis (EDA), and generate meaningful business insights through data analysis and visualization.

## Technologies Used

* Python
* Pandas
* Matplotlib

## Dataset

* Total Records: 9,800
* Total Columns: 18

## Data Cleaning

* Loaded the dataset using Pandas.
* Checked and handled missing values.
* Filled missing values in the Postal Code column.
* Checked for duplicate records.
* Converted Order Date and Ship Date into datetime format.
* Saved the cleaned dataset.

## Analysis Performed

* Total Sales Analysis
* Category-wise Sales Analysis
* Region-wise Sales Analysis
* Top 10 Products by Sales
* Top 10 States by Sales
* Monthly Sales Trend Analysis

## Visualizations

* Category-wise Sales Bar Chart
* Region-wise Sales Bar Chart
* Monthly Sales Trend Line Chart
* Top 10 States by Sales Bar Chart
* Top 10 Products by Sales Bar Chart

## Key Insights

* Technology generated the highest sales among all categories.
* The West region recorded the highest overall sales.
* California was the highest-performing state by sales.
* Canon imageCLASS 2200 Advanced Copier was the top-selling product.

## Project Structure

```
sales_analysis_project/
│
├── dataset/
│   ├── train.csv
│   └── cleaned_sales_data.csv
│
├── output/
│   ├── category_sales.png
│   ├── region_sales.png
│   ├── monthly_sales.png
│   ├── top10_states_sales.png
│   └── top10_products.png
│
├── python/
│   └── analysis.py
│
└── README.md


## How to Run the Project

### Step 1: Install Required Libraries


pip install pandas matplotlib


### Step 2: Navigate to Python Folder


cd python


### Step 3: Run the Analysis File


python analysis.py


## Future Improvements

* Build an interactive dashboard using Power BI or Tableau.
* Add customer segmentation analysis.
* Predict future sales using machine learning.
