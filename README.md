# Abunayyan Holding – Data & Technology CO-OP Assessment

Completed tasks by **Meshal Almasoud** for the Abunayyan Holding CO-OP Training Program (Data & Technology Division) practical assessment. All datasets are synthetic.

## Requirements

- **Python 3.x**
- **`pandas`** (used in `data_analytics/` and `business_applications/`)
- **`cybersecurity/`** uses only Python's built-in `csv` module (no external packages needed)

```bash
pip install pandas
```

## Completed Tasks

### 1. Data & Analytics (Task 03) — [`data_analytics/`](data_analytics/)
Python (`pandas`) script that generates a 100-row CSV dataset (`raw_data.csv`), removes duplicates, fills missing values, exports `cleaned_data.csv`, and reports change counts.

```bash
cd data_analytics
python clean_data.py
```

### 2. Business Applications (Task 04) — [`business_applications/`](business_applications/)
Python (`pandas`) script that validates 10 synthetic sales leads (`raw_leads.csv`), rejects rows missing a name or email, removes case-insensitive duplicate emails, and exports a Salesforce-ready CSV (`salesforce_leads.csv`) with separate counts (`10` total, `2` rejected, `2` duplicates removed, `6` ready).

```bash
cd business_applications
python prepare_leads.py
```

### 3. GitHub Activity (Task 05)
- **GitHub Profile:** https://github.com/MeshalFa
- **Featured Project:** [Visitor Flow & Peak Attendance Analysis](https://github.com/MeshalFa/visitor-flow-analysis) — built with Python (`pandas`, `matplotlib`, `seaborn`) to analyze 214,997 synthetic scan records across a 4-day mega tech conference (`src/generate_data.py`, `src/analyze_flow.py`, `src/visualize_flow.py`), generating gate performance metrics (`data/gate_performance_summary.csv`) and a peak-traffic dashboard (`reports/visitor_flow_dashboard.png`).

### 4. Cybersecurity (Task 02) — [`cybersecurity/`](cybersecurity/)
Brute-force login detection script using Python (`csv`) that counts failed login attempts per IP from `login_attempts.csv` and flags any IP with 5 or more failures in `security_alerts.csv`.

```bash
cd cybersecurity
python detect_bruteforce.py
```

Each task folder also contains its own script, CSV files, and `README.md` with details and run instructions.