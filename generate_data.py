import csv
import random
from datetime import datetime, timedelta
import os

# 1 Lakh Records (Codespace ke liye perfect aur safe)
num_records = 100000 

cities = ['Quetta', 'Karachi', 'Lahore', 'Islamabad', 'Peshawar', 'Multan', 'Faisalabad', 'Rawalpindi', 'Hyderabad', 'Gwadar', 'Sialkot', 'Sukkur']
products = [('Laptop', 50000, 250000), ('Mouse', 500, 3500), ('Keyboard', 1000, 8000), ('Monitor', 15000, 70000), ('Smartphone', 30000, 200000)]

start_date = datetime(2025, 1, 1)
end_date = datetime(2026, 4, 29)
delta_days = (end_date - start_date).days

os.makedirs('datasets', exist_ok=True)
print(f"🚀 Generating {num_records} records...")

with open('datasets/sales_data.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['transaction_id', 'product', 'amount', 'city', 'date'])
    for i in range(1, num_records + 1):
        prod_name, min_price, max_price = random.choice(products)
        amount = round(random.randint(min_price, max_price) / 100) * 100 
        city = random.choice(cities)
        date = (start_date + timedelta(days=random.randrange(delta_days))).strftime('%Y-%m-%d')
        writer.writerow([i, prod_name, amount, city, date])

print("✅ Data Generation Complete!")