-- 1
select * from trips;

-- 2
select * from cars where mileage > 100000;

-- 3
select * from trips where trip_cost > 3000;

-- 4
select * from users where registration_date > '2024-01-01';

-- 5
select * from cars where category = 'Business';

-- 6
select start_zone, count(*) as total
from trips
group by start_zone;

-- 7
select end_zone, count(*) as total
from trips
group by end_zone;

-- 8
select car_id, avg(trip_cost)
from trips
group by car_id;

-- 9
select car_id, sum(duration_minutes)
from trips
group by car_id;

-- 10
select start_zone, sum(trip_cost)
from trips
group by start_zone;

-- 11
select t.trip_id, u.full_name
from trips t
join users u
on t.user_id = u.user_id;

-- 12
select t.trip_id, c.model
from trips t
join cars c
on t.car_id = c.car_id;

-- 13
select t.trip_id, z.zone_name
from trips t
join zones z
on t.start_zone = z.zone_id;

-- 14
select c.model, count(t.trip_id)
from cars c
join trips t
on c.car_id = t.car_id
group by c.model;

-- 15
select z.zone_name, avg(t.trip_cost)
from zones z
join trips t
on z.zone_id = t.start_zone
group by z.zone_name;

-- 16
select car_id,
rank() over(order by sum(trip_cost) desc)
from trips
group by car_id;

-- 17
select trip_id,
sum(trip_cost) over(order by start_time)
from trips;

-- 18
select trip_id,
avg(trip_cost) over()
from trips;

-- 19
select trip_id,
row_number() over(order by trip_cost desc)
from trips;

-- 20
select trip_id,
dense_rank() over(order by duration_minutes desc)
from trips;

-- 21
with expensive_trips as (
    select *
    from trips
    where trip_cost > 3000
)
select * from expensive_trips;

-- 22
select *
from trips
where trip_cost > (
    select avg(trip_cost)
    from trips
);

-- 23
select *
from cars
where mileage = (
    select max(mileage)
    from cars
);

-- 24
with avg_cost as (
    select avg(trip_cost) as avg_price
    from trips
)
select *
from trips, avg_cost
where trip_cost > avg_price;

-- 25
select *
from users
where user_id in (
    select user_id
    from trips
);

-- 26
select date(start_time), sum(trip_cost)
from trips
group by date(start_time);

-- 27
select category, avg(mileage)
from cars
group by category;

-- 28
select model, max(mileage)
from cars
group by model;

-- 29
select start_zone, count(*)
from trips
group by start_zone
having count(*) > 50;

-- 30
select car_id, sum(trip_cost)
from trips
group by car_id
order by sum(trip_cost) desc
limit 5;