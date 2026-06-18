import random
import time
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql://postgres:Password@localhost:5432/analytics_db"
)

products = [
    ("Laptop","Electronics",50000),
    ("Mobile","Electronics",25000),
    ("Monitor","Electronics",12000),
    ("Chair","Furniture",4000),
    ("Table","Furniture",7000)
]

customers = [
    "Priya","Arun","Ram","Divya","Karthik",
    "Nisha","Vikram","Sneha","Ajay","Meena"
]

cities = [
    ("Chennai","Tamil Nadu"),
    ("Bangalore","Karnataka"),
    ("Hyderabad","Telangana"),
    ("Mumbai","Maharashtra")
]

while True:

    product, category, price = random.choice(products)
    customer = random.choice(customers)
    city, state = random.choice(cities)

    new_order = pd.DataFrame({
        "customer_name":[customer],
        "product":[product],
        "category":[category],
        "quantity":[random.randint(1,5)],
        "price":[price],
        "city":[city],
        "state":[state],
        "date":[pd.Timestamp.now().date()]
    })

    new_order.to_sql(
        "sales",
        engine,
        if_exists="append",
        index=False
    )

    print("New Order Added")

    time.sleep(5)