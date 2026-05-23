from faker import Faker
import pandas as pd
import random

fake = Faker("en_IN")

data = []

restaurants = ["Burger Hub", "Pizza Point", "Biryani House", "Food Court"]
status = ["Delivered", "Preparing", "Out for Delivery", "Cancelled"]

for i in range(100):
    row = {
        "order_id": i + 1,
        "customer_name": fake.name(),
        "restaurant_name": random.choice(restaurants),
        "order_amount": random.randint(150, 1200),
        "delivery_status": random.choice(status),
        "city": fake.city(),
        "order_time": fake.date_time_this_month()
    }
    data.append(row)

df = pd.DataFrame(data)

df.to_csv("sample_output_data.csv", index=False)


