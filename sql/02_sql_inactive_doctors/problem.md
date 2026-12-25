## SQL 2: All Doctors & Missing Completed Consultations

Using `doctors` and `consultations`, write a query using **`LEFT JOIN` and `COALESCE`** that returns **every doctor** whose completed consultation count is `0` (either no rows at all, or only `'cancelled'` consultations).

Output columns:
- `doctor_id`
- `name`
- `specialty`
- `completed_count` (must display `0`, not `NULL`)

Order by **`doctor_id ASC`**.

### Run Locally
```bash
python run_sql.py
```
