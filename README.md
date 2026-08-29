# Car Market Trends Analysis - Vois Tech Internship Minor Project

## Overview
This repository contains my minor project for the **Vois Tech Internship**. The project focuses on conducting an in-depth **Data Analytics** study on the second-hand vehicle market using the "Car Dekho" dataset. By leveraging Python and data analysis libraries, the project uncovers market trends, depreciation factors, and the relationship between vehicle age, usage, and selling price.

## Problem Statement
The second-hand vehicle market is highly fragmented, making it difficult to price used cars accurately. This project aims to analyze historical car sales data to uncover market trends, identify popular vehicle models, evaluate how fast different brands depreciate, and determine how factors like manufacturing year and kilometers driven impact the final selling price.

## End Users
* **Used Car Dealerships:** For competitive pricing intelligence and inventory management.
* **Individual Sellers:** To estimate the fair market value of their vehicles.
* **Second-hand Car Buyers:** To identify undervalued deals and avoid overpaying.
* **Market Researchers & Analysts:** To study automotive market trends and brand longevity.

## Dataset
* **Source:** Car Dekho Data (`1776311302-P3-Car Market Trends Analysis with Car Dekho Data.csv`)
* **Size:** 301 records, 98 unique vehicle models
* **Features:** Car_Name, Year, Selling_Price, Present_Price, Kms_Driven, Fuel_Type, Seller_Type, Transmission, Owner
* **Scope:** Vehicles manufactured between 2003 and 2018 (including both Cars and Two-Wheelers).

## Technology Stack
* **Language:** Python 3
* **Data Manipulation:** Pandas, NumPy
* **Data Visualization:** Matplotlib, Seaborn
* **Environment:** Jupyter Notebook (`Car_Market_Trends_Analysis.ipynb`)

## Key Findings & Results
1. **Most Popular Vehicle:** Honda City is the most sold vehicle in the dataset (26 units).
2. **Market Makeup:** 96% of the market consists of single-owner vehicles, heavily dominated by Petrol engines.
3. **Depreciation:** Premium brands (e.g., Toyota Land Cruiser) lose the most absolute value in Lakhs, while budget brands and bikes hold their value better percentage-wise.
4. **Price Drivers:** A strong negative correlation is observed between Selling Price, Vehicle Age, and Kilometers Driven.

## Repository Contents
* `Car_Market_Trends_Analysis.ipynb`: The main Jupyter Notebook containing the code, Exploratory Data Analysis (EDA), and solutions to 25 specific business questions.
* `*.csv`: The original dataset used for analysis.
* `*.png`: Generated data visualization charts (Top 10 Sold, Fuel Type Distribution, Price vs Year, Depreciation by Brand).
* `create_notebook.py`: Python script used to automate the generation of the Jupyter Notebook.
* `build_ppt.py`: Python script demonstrating `python-pptx` usage for automating presentation generation.

## How to Run
1. Clone the repository: `git clone https://github.com/shanmukh-dotcom/minor-project-for-vois-internship.git`
2. Install dependencies: `pip install pandas numpy matplotlib seaborn jupyter`
3. Launch Jupyter Notebook: `jupyter notebook`
4. Open `Car_Market_Trends_Analysis.ipynb` and run the cells.
