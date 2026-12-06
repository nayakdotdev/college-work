# NumPy Vectorized Operations and Batch Processing:
# A company maintains the monthly sales of four products in a NumPy array of shape 4
# × 5, where each row represents a product and each column represents a month.
# Generate the sales data randomly and perform the following operations:
# a. Add 10% commission to every sales value using a vectorized operation.
# b. Increase the sales of all products by 500 units using a batch operation.
# c. Calculate the total sales of each product.
# d. Calculate the total sales of each month.
# e. Identify the product having the highest total sales.
# f. Display the modified sales matrix.

import numpy as np
sales=np.random.randint(1000,5000,(4,5))
print("Original Sales:\n",sales)
sales=sales*1.10
sales=sales+500
print("Product-wise Sales:",np.sum(sales,axis=1))
print("Month-wise Sales:",np.sum(sales,axis=0))
total=np.sum(sales,axis=1)
print("Highest Sales Product: Product",np.argmax(total)+1)
print("Modified Sales Matrix:\n",sales)