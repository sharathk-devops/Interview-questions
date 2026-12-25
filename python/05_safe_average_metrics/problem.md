## 5. Safe Average of Dirty Metric Values

Real-world CSV/API datasets often contain dirty entries. Given a list `values`, compute the average of all **valid finite numbers** rounded to **2 decimal places**:
- Accept: `int`, `float`, and numeric strings like `"12.5"` or `" 7 "`.
- Ignore (do NOT crash on): `None`, booleans (`True`/`False`), empty/whitespace strings, non-numeric text (`"N/A"`, `"abc"`), `NaN`, and `inf` / `-inf`.
- Return `None` if `values` is `None`, empty, or contains zero valid numbers.

### Sample Input & Output
```python
safe_average([10, "20.5", None, True, "N/A", float("nan"), float("inf"), " 30 "])
# -> 20.17

safe_average([None, "bad", False])
# -> None
```
