from faker import Faker
import random
import pandas as pd
from sqlalchemy import create_engine

fake = Faker()

engine = create_engine(
    "postgresql+psycopg2://postgres:123123@localhost:5432/carsharing"
)

# users
users = []

for i in range(100):
    users.append({
        "full_name": fake.name(),
        "registration_date": fake.date_between(
            start_date='-2y',
            end_date='today'
        )
    })

df_users = pd.DataFrame(users)
df_users.to_sql("users", engine, if_exists="append", index=False)

# cars
cars = []

models = [
    "Toyota Camry",
    "Hyundai Solaris",
    "Kia Rio",
    "Volkswagen Polo",
    "Tesla Model 3"
]

categories = ["Econom", "Comfort", "Business"]

for i in range(50):
    cars.append({
        "model": random.choice(models),
        "category": random.choice(categories),
        "mileage": random.randint(10000, 200000)
    })

df_cars = pd.DataFrame(cars)
df_cars.to_sql("cars", engine, if_exists="append", index=False)

# zones
zones = [
    "Центр",
    "Аэропорт",
    "Вокзал",
    "Спальный район",
    "ТЦ Mega"
]

df_zones = pd.DataFrame({
    "zone_name": zones
})

df_zones.to_sql("zones", engine, if_exists="append", index=False)

# trips
trips = []

for i in range(1000):
    duration = random.randint(5, 120)

    trips.append({
        "user_id": random.randint(1, 100),
        "car_id": random.randint(1, 50),
        "start_zone": random.randint(1, 5),
        "end_zone": random.randint(1, 5),
        "start_time": fake.date_time_between(
            start_date='-1y',
            end_date='now'
        ),
        "end_time": fake.date_time_between(
            start_date='-1y',
            end_date='now'
        ),
        "duration_minutes": duration,
        "trip_cost": duration * random.randint(20, 50)
    })

df_trips = pd.DataFrame(trips)
df_trips.to_sql("trips", engine, if_exists="append", index=False)

print("данные успешно созданы")