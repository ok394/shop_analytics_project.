import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt

engine = create_engine(
    "postgresql+psycopg2://postgres:123123@localhost:5432/carsharing"
)

query = """
select *
from trips
"""

df = pd.read_sql(query, engine)

df["start_time"] = pd.to_datetime(df["start_time"])

df.set_index("start_time", inplace=True)

# динамика выручки
daily_revenue = df["trip_cost"].resample("D").sum()

# скользящее среднее
rolling_mean = daily_revenue.rolling(7).mean()

# процентное изменение
pct_change = daily_revenue.pct_change()

# сводная таблица
pivot = pd.pivot_table(
    df,
    values="trip_cost",
    index=df.index.month,
    aggfunc="sum"
)

# очистка данных
df.fillna(0, inplace=True)

# графики
fig, axs = plt.subplots(5, 1, figsize=(14, 24))

# line chart
axs[0].plot(daily_revenue.index, daily_revenue.values)
axs[0].set_title("Динамика выручки")

# bar chart
top_zones = df.groupby("start_zone")["trip_cost"].sum()

axs[1].bar(top_zones.index.astype(str), top_zones.values)
axs[1].set_title("Популярные зоны")

# pie chart
category_counts = df["car_id"].value_counts().head(5)

axs[2].pie(
    category_counts.values,
    labels=category_counts.index
)

axs[2].set_title("Топ автомобилей")

# scatter plot
axs[3].scatter(
    df["duration_minutes"],
    df["trip_cost"]
)

axs[3].set_title("Длительность и стоимость")

# histogram
axs[4].hist(df["trip_cost"], bins=20)

axs[4].set_title("Распределение стоимости поездок")

plt.tight_layout()

plt.savefig("dashboard.png")

plt.show()