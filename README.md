# Hands-On Codespace Assessment — Vinay Singh

Welcome! This repository contains **5 Python coding problems** and **3 SQL query problems** designed to run directly inside **GitHub Codespaces** (no external packages needed — pure Python 3 + SQLite).

## Folder Structure

### Python (`/python/`)
| # | Folder | Topic |
|---:|---|---|
| 1 | `python/01_normalize_symptom_tags/` | String Manipulation & Normalization |
| 2 | `python/02_count_valid_orders/` | Hash Maps & Frequency Counting |
| 3 | `python/03_rank_loan_applicants/` | Sorting with Custom Comparators |
| 4 | `python/04_max_rolling_revenue/` | Two-Pointer / Sliding Window Basics |
| 5 | `python/05_safe_average_metrics/` | Defensive Coding & Edge-Case Handling |

### SQL (`/sql/`)
Shared database files: `sql/schema.sql` and `sql/seed.sql`.

| # | Folder | Topic |
|---:|---|---|
| 1 | `sql/01_sql_completed_summary/` | Filtering, Aggregation & `GROUP BY` |
| 2 | `sql/02_sql_inactive_doctors/` | `LEFT JOIN` & Finding Missing Records |
| 3 | `sql/03_sql_top_loans_window/` | CTE & Window Functions (`DENSE_RANK()`) |

## How to Run (Auto-Records Every Attempt!)
- **Python problem:** edit `starter.py` and run `python run_tests.py`
- **SQL problem:** edit `starter.sql` and run `python run_sql.py`

Every run automatically saves your code, output, and timestamp to **`submissions/latest_answers.md`** and updates **`vinay_singh_answers.zip`**.

## End of Interview
Download **`vinay_singh_answers.zip`** (or run `python submit.py --push` if you have collaborator access).
