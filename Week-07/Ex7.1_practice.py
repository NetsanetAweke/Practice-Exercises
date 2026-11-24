# Task 1
import numpy as np
sales= np.array([
    [
        [1200, 1500, 1800],
        [2000, 2200, 2500]
    ],
    [
        [1400, 1600, 1900],
        [2100, 2300, 2600],
    ],

])

# task 2
print(sales)

# Task 3
for value in np.nditer(sales):
    print(value)

# Task 4
for store in range(2):
    for month in range(2):
        for record in range(3):
            print(sales[store][month][record])

# Task 5
total_sales = 0
for value in np.nditer(sales):
    total_sales += value
print("Total sales:", total_sales)

# Task 6
record_count = 0

for value in np.nditer(sales):
    record_count += 1

average_sales = total_sales / record_count
print("Number of records:", record_count)
print(f"Average sales: ${average_sales:.2f}")

# Task 7
highest_sales = sales[0][0][0]
for value in np.nditer(sales):
    if value > highest_sales:
        highest_sales = value
print("Highest sales:", highest_sales)

