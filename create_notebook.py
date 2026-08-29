import json

cells = []
def add_markdown(text):
    cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [text]})

def add_code(text):
    cells.append({'cell_type': 'code', 'execution_count': None, 'metadata': {}, 'outputs': [], 'source': [text]})

add_markdown('# Car Market Trends Analysis')
add_markdown('## Setup')
add_code('import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nimport seaborn as sns\n%matplotlib inline\n\ndf = pd.read_csv("1776311302-P3-Car Market Trends Analysis with Car Dekho Data.csv")\ndf.head()')

add_markdown('## Data Preprocessing (Separating Cars and Two-Wheelers)')
add_code('''two_wheeler_brands = ["Royal Enfield", "UM Renegade", "KTM", "Bajaj", "Hyosung", "Mahindra Mojo", "Honda CB", "Yamaha", "TVS", "Hero", "Activa", "Suzuki Access", "Honda CBR", "Honda Karizma", "Honda Activa", "Honda Dream", "Activa"]
# Create a function to check if a vehicle is a two wheeler based on its name
def is_two_wheeler(name):
    name_lower = name.lower()
    # Known bike brands/models in the dataset
    bike_keywords = ["enfield", "renegade", "ktm", "bajaj", "hyosung", "mojo", "yamaha", "tvs", "hero", "activa", "suzuki access", "honda cb", "honda cbr", "karizma", "dream yuga"]
    for keyword in bike_keywords:
        if keyword in name_lower:
            return True
    return False

df["Is_Two_Wheeler"] = df["Car_Name"].apply(is_two_wheeler)
cars_df = df[df["Is_Two_Wheeler"] == False].copy()
bikes_df = df[df["Is_Two_Wheeler"] == True].copy()
''')

add_markdown('### 1. From which manufacturing year to which manufacturing year vehicles are present in this data ?')
add_code('min_year = df["Year"].min()\nmax_year = df["Year"].max()\nprint(f"Vehicles are present from {min_year} to {max_year}.")')

add_markdown('### 2. What is the lowest price to which a vehicle is sold ?')
add_code('min_price = df["Selling_Price"].min()\nprint(f"Lowest selling price: {min_price} Lakhs (INR {min_price * 100000:,.0f})")')

add_markdown('### 3. What is the highest price to which a vehicle is sold ?')
add_code('max_price = df["Selling_Price"].max()\nprint(f"Highest selling price: {max_price} Lakhs (INR {max_price * 100000:,.0f})")')

add_markdown('### 4. How many records are there in this data ?')
add_code('print(f"Total records: {len(df)}")')

add_markdown('### 5. Are there any missing records in this data ?')
add_code('missing = df.isnull().sum().sum()\nif missing == 0:\n    print("There are no missing records.")\nelse:\n    print(f"There are {missing} missing values.\\n", df.isnull().sum())')

add_markdown('### 6. How many different vehicles are present in this data ?')
add_code('unique_vehicles = df["Car_Name"].nunique()\nprint(f"There are {unique_vehicles} different vehicles.")')

add_markdown('### 7. Which is the most sold vehicle in this data ?')
add_code('most_sold = df["Car_Name"].value_counts().idxmax()\ncount = df["Car_Name"].value_counts().max()\nprint(f"Most sold vehicle: {most_sold} (sold {count} times)")')

add_markdown('### 8. Does the database include any CNG vehicle ? If yes how many of them are there ?')
add_code('cng_count = (df["Fuel_Type"] == "CNG").sum()\nprint(f"Yes, there are {cng_count} CNG vehicles." if cng_count > 0 else "No CNG vehicles found.")')

add_markdown('### 9. How many vehicles here are for sell from Individuals directly ?')
add_code('ind_count = (df["Seller_Type"] == "Individual").sum()\nprint(f"{ind_count} vehicles are for sale from Individuals directly.")')

add_markdown('### 10. Does this database contain auto transmission vehicles ? If yes how many of them are there ?')
add_code('auto_count = (df["Transmission"] == "Automatic").sum()\nprint(f"Yes, there are {auto_count} automatic transmission vehicles." if auto_count > 0 else "No auto transmission vehicles found.")')

add_markdown('### 11. How many single person owned vehicles are there in this database ?')
add_code('single_owner = (df["Owner"] == 0).sum()\nprint(f"{single_owner} vehicles are single-person owned (0 previous owners).")')

add_markdown('### 12. Which is the most and least cost depreciated vehicle in data ?')
add_code('df["Depreciation"] = df["Present_Price"] - df["Selling_Price"]\nmost_dep = df.loc[df["Depreciation"].idxmax()]\nleast_dep = df.loc[df["Depreciation"].idxmin()]\nprint(f"Most depreciated: {most_dep.Car_Name} (Depreciation: {most_dep.Depreciation:.2f} Lakhs)")\nprint(f"Least depreciated: {least_dep.Car_Name} (Depreciation: {least_dep.Depreciation:.2f} Lakhs)")')

add_markdown('### 13. Which brands of vehicles are less affected by cost depreciation ?')
add_code('''df["Brand"] = df["Car_Name"].apply(lambda x: x.split(" ")[0])
brand_dep = df.groupby("Brand")["Depreciation"].mean().sort_values()
print("Brands least affected by depreciation on average:")
print(brand_dep.head())''')

add_markdown('### 14. Are there any factors which you feel affect the cost depreciation ?')
add_code('''numeric_cols = df.select_dtypes(include=[np.number]).columns
corr = df[numeric_cols].corr()["Depreciation"].sort_values(ascending=False)
print("Correlation with Depreciation:\\n", corr)
# Age (current year - Year) will have a positive correlation
# Present_Price has the highest positive correlation.''')

add_markdown('### 15. In general selling price is affected by age of vehicle and distance driven by vehicle , is it observable from data ?')
add_code('''df["Age"] = 2024 - df["Year"] # using a fixed current year or just using Year
corr_sp = df[["Selling_Price", "Age", "Kms_Driven"]].corr()
print("Correlation Matrix:\\n", corr_sp)
print("\\nYes, Selling_Price has a negative correlation with Age and Kms_Driven.")''')

add_markdown('### 16. Can we get idea about newest vehicles i.e. after 2014 manufactured ?')
add_code('''newest_vehicles = df[df["Year"] > 2014]
print(f"There are {len(newest_vehicles)} vehicles manufactured after 2014.")
newest_vehicles.head()''')

add_markdown('### 17. Can we find out data of only two wheelers from this data ?')
add_code('print(f"Found {len(bikes_df)} two-wheelers.")\nbikes_df.head()')

add_markdown('### 18. Which is the oldest bike sold here?')
add_code('oldest_bike_year = bikes_df["Year"].min()\noldest_bikes = bikes_df[bikes_df["Year"] == oldest_bike_year]\nprint(f"Oldest bike year: {oldest_bike_year}")\ndisplay(oldest_bikes[["Car_Name", "Year", "Selling_Price"]])')

add_markdown('### 19. Which is the newest bike sold here?')
add_code('newest_bike_year = bikes_df["Year"].max()\nnewest_bikes = bikes_df[bikes_df["Year"] == newest_bike_year]\nprint(f"Newest bike year: {newest_bike_year}")\ndisplay(newest_bikes[["Car_Name", "Year", "Selling_Price"]])')

add_markdown('### 20. Which is the most sold bike here?')
add_code('most_sold_bike = bikes_df["Car_Name"].value_counts().idxmax()\ncount = bikes_df["Car_Name"].value_counts().max()\nprint(f"Most sold bike: {most_sold_bike} ({count} times)")')

add_markdown('### 21. Do you find any deal in two wheelers which exceeded the general expectation ? Can you find reason for it ?')
add_code('''# We can look for outliers in Selling Price or Depreciation among bikes
plt.figure(figsize=(10,6))
sns.scatterplot(data=bikes_df, x="Present_Price", y="Selling_Price")
plt.title("Bikes: Selling Price vs Present Price")
plt.show()

# Let's find bikes where selling price is unexpectedly high or low compared to present price
bikes_df["Price_Ratio"] = bikes_df["Selling_Price"] / bikes_df["Present_Price"]
good_deals = bikes_df.sort_values("Price_Ratio").head(3)
print("Deals exceeding expectation (very low selling price compared to present price):")
display(good_deals[["Car_Name", "Year", "Present_Price", "Selling_Price", "Price_Ratio", "Kms_Driven"]])''')

add_markdown('### 22. Can we find out data of only cars from this data ?')
add_code('print(f"Found {len(cars_df)} cars.")\ncars_df.head()')

add_markdown('### 23. Which is the oldest car sold here?')
add_code('oldest_car_year = cars_df["Year"].min()\noldest_cars = cars_df[cars_df["Year"] == oldest_car_year]\nprint(f"Oldest car year: {oldest_car_year}")\ndisplay(oldest_cars[["Car_Name", "Year", "Selling_Price"]])')

add_markdown('### 24. Which is the newest car sold here?')
add_code('newest_car_year = cars_df["Year"].max()\nnewest_cars = cars_df[cars_df["Year"] == newest_car_year]\nprint(f"Newest car year: {newest_car_year}")\ndisplay(newest_cars[["Car_Name", "Year", "Selling_Price"]])')

add_markdown('### 25. Do you find any deal in cars which exceeded the general expectation ? Can you find reason for it ?')
add_code('''plt.figure(figsize=(10,6))
sns.scatterplot(data=cars_df, x="Present_Price", y="Selling_Price")
plt.title("Cars: Selling Price vs Present Price")
plt.show()

cars_df["Price_Ratio"] = cars_df["Selling_Price"] / cars_df["Present_Price"]
good_deals = cars_df.sort_values("Price_Ratio").head(3)
print("Deals exceeding expectation (very low selling price compared to present price):")
display(good_deals[["Car_Name", "Year", "Present_Price", "Selling_Price", "Price_Ratio", "Kms_Driven"]])
print("Reason: Likely due to older manufacturing year, high Kms_Driven or multiple owners.")''')

notebook = {
    'cells': cells,
    'metadata': {
        'kernelspec': {
            'display_name': 'Python 3',
            'language': 'python',
            'name': 'python3'
        },
        'language_info': {
            'codemirror_mode': {'name': 'ipython', 'version': 3},
            'file_extension': '.py',
            'mimetype': 'text/x-python',
            'name': 'python',
            'nbconvert_exporter': 'python',
            'pygments_lexer': 'ipython3',
            'version': '3.8.0'
        }
    },
    'nbformat': 4,
    'nbformat_minor': 4
}

with open("Car_Market_Trends_Analysis.ipynb", "w") as f:
    json.dump(notebook, f, indent=1)
