# MongoDB Aggregation Pipeline

## Objective
Design a complex MongoDB aggregation pipeline to analyze customer purchase behavior.

## Task
1. Write a Python function `run_aggregation(collection)` that receives a PyMongo collection object.
2. The collection (`orders`) contains documents like `{"order_id": 1, "customer_id": 101, "total": 250, "date": "2025-01-15", "month": "2025-01"}`.
3. Your pipeline should:
   - Filter for orders placed in the year `2025` (using the `month` string prefix or `date`).
   - Group by the `month` field (e.g. `2025-01`).
   - Calculate the `active_customers` (number of distinct `customer_id`s per month). *If you have trouble calculating the array size in the aggregation, you may instead return the array of distinct IDs as `unique_customers`*.
   - Calculate the `average_order_value`.
   - Sort by month chronologically.
4. Return the result as a list of dictionaries.

## Instructions
1. Implement your logic in `aggregation.py`.
2. The autograder will populate an in-memory MongoDB collection using `mongomock`, pass it to your function, and verify the output.
