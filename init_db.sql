create table users (
    user_id serial primary key,
    full_name varchar(100),
    registration_date date
);

create table cars (
    car_id serial primary key,
    model varchar(100),
    category varchar(50),
    mileage integer
);

create table zones (
    zone_id serial primary key,
    zone_name varchar(100)
);

create table trips (
    trip_id serial primary key,
    user_id integer references users(user_id),
    car_id integer references cars(car_id),
    start_zone integer references zones(zone_id),
    end_zone integer references zones(zone_id),
    start_time timestamp,
    end_time timestamp,
    duration_minutes integer,
    trip_cost numeric(10,2)
);