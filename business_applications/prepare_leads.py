import pandas as pd

data = pd.read_csv("raw_leads.csv")

total = len(data)

data = data.dropna(subset=["name", "email"])
after_missing = len(data)  
rejected = total - after_missing

data["email"] = data["email"].str.lower()

data = data.drop_duplicates(subset=["email"])
after_duplicates = len(data)  
duplicates = after_missing - after_duplicates

data["First Name"] = data["name"].str.split(" ").str[0]
data["Last Name"] = data["name"].str.split(" ").str[1]
data["Company"] = data["company"]
data["Email"] = data["email"]
data["Lead Status"] = data["status"]

salesforce_data = data[["First Name", "Last Name", "Company", "Email", "Lead Status"]]
salesforce_data.to_csv("salesforce_leads.csv" , index=False)


print("Total leads:", total)
print("Rejected leads:", rejected)
print("Duplicate emails removed:", duplicates)
print("Ready for Salesforce:", after_duplicates)