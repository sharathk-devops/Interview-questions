## 2. Count Valid Orders by Category

Given a list of order dictionaries `orders` (each ideally containing `"category"` and `"status"`):
1. Ignore records that are missing `"category"` / `"status"`, have empty category names, or whose status is `"cancelled"` (case-insensitive).
2. Normalize category names by trimming whitespace and lowercasing.
3. Count valid orders per category in a dictionary.
4. Identify the **top category** (highest count; break ties **alphabetically** by category name).
5. Return `(counts_dict, top_category)` — return `({}, None)` if no valid orders exist.

### Sample Input & Output
```python
orders = [
    {"category": "Electronics", "status": "paid"},
    {"category": "Books", "status": "Cancelled"},
    {"category": "electronics ", "status": "shipped"},
    {"category": "Books", "status": "paid"},
    {"category": "Home", "status": "paid"},
    {"category": "", "status": "paid"},
]
count_valid_orders(orders)
# -> ({"electronics": 2, "books": 1, "home": 1}, "electronics")
```
