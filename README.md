# Sales Data Analysis

A small Python project that reads a CSV file of product sales and analyzes it with pandas and matplotlib.

## What it does

- Reads `sales.csv` (columns: product, price, quantity).
- Computes revenue per product by multiplying price by quantity.
- Sums the revenue to get the total, and computes each price as a ratio of the total price.
- Prints the table, the total revenue and the average price.
- Draws three charts: a bar chart (revenue per product), a pie chart (revenue share) and a line chart (quantity sold).

## How to run

1. Install the libraries:

   ```
   pip install pandas matplotlib
   ```

2. Keep `sales.py` and `sales.csv` in the same folder, then run:

   ```
   python sales.py
   ```
