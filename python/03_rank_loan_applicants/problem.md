## 3. Rank Loan Applicants (Multi-Criteria Sort)

Given a list of applicant dicts `{"name": str, "approved": bool, "score": int, "income": int}`:
Return a **new sorted list** of applicant names (do NOT mutate the input list!) ordered by:
1. `approved`: **`True` before `False`**
2. `score`: **highest first** (descending)
3. `income`: **highest first** (descending)
4. `name`: **alphabetical** (ascending, case-insensitive)

### Sample Input & Output
```python
applicants = [
    {"name": "Rohan", "approved": False, "score": 820, "income": 90000},
    {"name": "Diya",  "approved": True,  "score": 760, "income": 70000},
    {"name": "aarav", "approved": True,  "score": 760, "income": 85000},
    {"name": "Meera", "approved": True,  "score": 760, "income": 85000},
]
rank_applicants(applicants)
# -> ["aarav", "Meera", "Diya", "Rohan"]
```
