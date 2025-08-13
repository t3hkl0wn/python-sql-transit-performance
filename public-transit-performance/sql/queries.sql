-- Average delay per route
SELECT route_id, AVG(delay_minutes) AS avg_delay
FROM transit_performance
GROUP BY route_id
ORDER BY avg_delay DESC;

-- Total ridership per route
SELECT route_id, SUM(ridership_count) AS total_riders
FROM transit_performance
GROUP BY route_id
ORDER BY total_riders DESC;

-- Peak hour analysis
SELECT strftime('%H', scheduled_time) AS hour, SUM(ridership_count) AS total_riders
FROM transit_performance
GROUP BY hour
ORDER BY total_riders DESC;
