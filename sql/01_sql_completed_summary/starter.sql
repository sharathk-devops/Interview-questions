-- Write your SQL query below
SELECT
    doctor_id,
    COUNT(*) AS completed_count
FROM consultations
GROUP BY doctor_id;
