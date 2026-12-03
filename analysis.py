import pandas as pd

sales = pd.DataFrame({
    "Product": ["Pen", "Book", "Bag", "Pen", "Book", "Bag"],
    "Units": [10, 5, 2, 8, 7, 1],
    "Price": [10, 50, 500, 10, 50, 500]
})
sales["Revenue"] = sales["Units"] * sales["Price"]
print("Sales data:\n", sales)
print("\nRevenue by product:\n", sales.groupby("Product")["Revenue"].sum())
print("\nTotal revenue:", sales["Revenue"].sum())
