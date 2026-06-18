import pandas as pd
from sqlalchemy import create_engine

# Read CSV
df = pd.read_csv("data/sales.csv")

# Connect PostgreSQL
engine = create_engine(
    "postgresql://postgres:Password@localhost:5432/analytics_db"
)

# Load data into PostgreSQL
df.to_sql(
    "sales",
    engine,
    if_exists="replace",
    index=False
)

print("Data Loaded Successfully!")