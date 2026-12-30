# Task 04: Business Applications

Cleans 10 synthetic sales leads by dropping rows missing a name or email, removing case-insensitive duplicate emails, and exporting a Salesforce-ready CSV.

## Files
- `raw_leads.csv` — Input (10 sample leads)
- `prepare_leads.py` — Cleaning script
- `salesforce_leads.csv` — Cleaned output (`First Name`, `Last Name`, `Company`, `Email`, `Lead Status`)

## Run
Requires `pandas` (`pip install pandas`).

```bash
cd business_applications
python prepare_leads.py
```

## Output
```text
Total leads: 10
Rejected leads: 2
Duplicate emails removed: 2
Ready for Salesforce: 6
```