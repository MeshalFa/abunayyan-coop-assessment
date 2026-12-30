import pandas as pd

ids = list(range(1, 91))
departments = ["IT", "HR", "Sales", "Finance", "Operations"] * 18
amounts = [300, 400, 500, 600, 700] * 18

departments[10] = None
departments[20] = None
departments[30] = None
departments[40] = None
departments[50] = None

amounts[12] = None
amounts[22] = None
amounts[32] = None
amounts[42] = None
amounts[52] = None

table = pd.DataFrame({
    "id": ids,
    "department": departments,
    "amount": amounts
})

first_10 = table.head(10)
raw_data = pd.concat([table, first_10], ignore_index=True)
raw_data.to_csv("raw_data.csv", index=False)

data = pd.read_csv("raw_data.csv")

before = len(data)
data = data.drop_duplicates()
after = len(data)
duplicates_removed = before - after

empty_dept = data["department"].isnull()
missing_dept = empty_dept.sum()

empty_amount = data["amount"].isnull()
missing_amount = empty_amount.sum()

data["department"] = data["department"].fillna("Unknown")

avg_amount = data["amount"].mean()
data["amount"] = data["amount"].fillna(avg_amount)

data.to_csv("cleaned_data.csv", index=False)

print("Rows before cleaning:", before)
print("Duplicates removed:", duplicates_removed)
print("Missing departments fixed:", missing_dept)
print("Missing amounts fixed:", missing_amount)
print("Rows after cleaning:", after)