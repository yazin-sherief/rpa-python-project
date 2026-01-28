import pandas as pd

data = {
    "Name": ["Rahul", "Ayesha", "Kiran"],
    "Amount": [1200, 1500, 1800]
}

df = pd.DataFrame(data)
df.to_excel("orders.xlsx", index=False)

print("Excel file created successfully 📊")
