## 4. Maximum Rolling Revenue Window

Given a list of daily revenue integers `revenues` and a window size `k`:
Find the contiguous window of length `k` with the **maximum total revenue** in **`O(n)` time** using a sliding window (do NOT use nested loops).

Return a tuple: `(max_sum, start_index)` — if multiple windows tie, return the **earliest** `start_index`.
If `k <= 0` or `k > len(revenues)`, raise `ValueError`.

### Sample Input & Output
```python
max_rolling_revenue([100, 200, 300, 250, 50, 400], 3)
# -> (750, 1)  # window [200, 300, 250] starting at index 1
```
