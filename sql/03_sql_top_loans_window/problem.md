## SQL 3: Top 2 Approved Loans per Branch

Using `loan_applications`, write a query using a **CTE and `DENSE_RANK()`** to return the **top 2 highest approved loan applications (`status = 'approved'`) per branch** (include ties at rank 2!).

Output columns:
- `branch`
- `applicant`
- `amount`
- `branch_rank`

Order by **`branch ASC, branch_rank ASC, applicant ASC`**.

### Run Locally
```bash
python run_sql.py
```
