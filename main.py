# main.py

# 1. Import libraries with their standard aliases
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Use Pandas to create a DataFrame from a Python dictionary
data = {
    "product_name": ["Laptop", "Mouse", "Keyboard", "Monitor"],
    "units_sold": [25, 120, 80, 45],
    "price_per_unit": [1200, 25, 75, 300],
}
sales_df = pd.DataFrame(data)

# 3. Use Pandas for "Feature Engineering" - creating a new column
# This is a vectorized operation, just like in NumPy. No loop needed!
sales_df["total_revenue"] = sales_df["units_sold"] * sales_df["price_per_unit"]

# 4. Perform a quick analysis
print("--- Sales Data ---")
print(sales_df)

print("\n--- Summary Statistics ---")
# describe() gives you key stats for all numerical columns
print(sales_df.describe())

# 5. Visualize the data using Seaborn
print("\n--- Generating Visualization ---")
sns.set_theme(style="whitegrid")  # Sets a nice visual theme

# Create a bar plot to show revenue by product
plt.figure(figsize=(10, 6))  # Create a plot figure of a specific size
barplot = sns.barplot(
    x="product_name",
    y="total_revenue",
    data=sales_df,
    palette="viridis",  # A nice color scheme
)

# Add title and labels for clarity
plt.title("Total Revenue by Product", fontsize=16)
plt.xlabel("Product", fontsize=12)
plt.ylabel("Total Revenue ($)", fontsize=12)

# Show the plot
plt.show()

print("\nDone.")
