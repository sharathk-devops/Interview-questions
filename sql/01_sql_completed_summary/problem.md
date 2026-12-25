## SQL 1: Completed Consultations Summary

Using the `consultations` table (see `../schema.sql` & `../seed.sql`), return:
- `doctor_id`
- `completed_count` (count of rows with `status = 'completed'`)
- `total_fees` (`SUM(fee)`)
- `avg_fee` (`AVG(fee)`)

Only include doctors with **at least 2 completed consultations** (`HAVING COUNT(*) >= 2`).
Order by **`total_fees DESC, doctor_id ASC`**.

### Run Locally
```bash
python run_sql.py
```
