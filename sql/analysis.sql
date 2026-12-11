-- Uber Trip Data Analysis
-- Table: uber_trips
-- SQLite examples; adjust table and field names as needed.

-- 1. Overall trip and fare KPIs
SELECT COUNT(*) AS total_trips,
       ROUND(SUM(fare_amount), 2) AS total_fare_amount,
       ROUND(AVG(fare_amount), 2) AS average_fare,
       ROUND(MIN(fare_amount), 2) AS minimum_fare,
       ROUND(MAX(fare_amount), 2) AS maximum_fare
FROM uber_trips
WHERE fare_amount >= 0;

-- 2. Demand by pickup hour
SELECT CAST(strftime('%H', pickup_datetime) AS INTEGER) AS pickup_hour,
       COUNT(*) AS trip_count
FROM uber_trips
WHERE pickup_datetime IS NOT NULL
GROUP BY CAST(strftime('%H', pickup_datetime) AS INTEGER)
ORDER BY pickup_hour;

-- 3. Demand by weekday (SQLite: 0=Sunday through 6=Saturday)
SELECT strftime('%w', pickup_datetime) AS weekday_number,
       COUNT(*) AS trip_count
FROM uber_trips
WHERE pickup_datetime IS NOT NULL
GROUP BY strftime('%w', pickup_datetime)
ORDER BY weekday_number;

-- 4. Monthly demand
SELECT strftime('%Y-%m', pickup_datetime) AS pickup_month,
       COUNT(*) AS trip_count
FROM uber_trips
WHERE pickup_datetime IS NOT NULL
GROUP BY strftime('%Y-%m', pickup_datetime)
ORDER BY pickup_month;

-- 5. Average fare by pickup hour
SELECT CAST(strftime('%H', pickup_datetime) AS INTEGER) AS pickup_hour,
       COUNT(*) AS trip_count,
       ROUND(AVG(fare_amount), 2) AS average_fare
FROM uber_trips
WHERE pickup_datetime IS NOT NULL AND fare_amount >= 0
GROUP BY CAST(strftime('%H', pickup_datetime) AS INTEGER)
ORDER BY pickup_hour;

-- 6. Trips and average fare by passenger count
SELECT passenger_count,
       COUNT(*) AS trip_count,
       ROUND(AVG(fare_amount), 2) AS average_fare
FROM uber_trips
WHERE passenger_count IS NOT NULL AND fare_amount >= 0
GROUP BY passenger_count
ORDER BY passenger_count;

-- 7. Basic data-quality checks
SELECT COUNT(*) AS total_rows,
       SUM(CASE WHEN pickup_datetime IS NULL THEN 1 ELSE 0 END) AS missing_pickup_time,
       SUM(CASE WHEN fare_amount IS NULL THEN 1 ELSE 0 END) AS missing_fare,
       SUM(CASE WHEN passenger_count IS NULL THEN 1 ELSE 0 END) AS missing_passenger_count
FROM uber_trips;
