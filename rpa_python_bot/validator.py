import pandas as pd

df = pd.read_excel("orders.xlsx")

print("Validating orders...\n")

for index, row in df.iterrows():
    if row["Amount"] <= 0:
        print(f"❌ Invalid amount for {row['Name']}")
    else:
        print(f"✅ {row['Name']} - Amount OK")
