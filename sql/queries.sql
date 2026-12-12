-- SQL queries for the Kenya Food Prices Capstone Project

-- =====================================================
-- PROJECT: Analysis of Food Price Trends and Market
-- Differences in Kenya (2006–2026)
-- DATA SOURCE: WFP Kenya Food Prices
-- =====================================================


-- QUERY 1: Identify the 10 most frequently recorded commodities

SELECT
    commodity,
    COUNT(*) AS total_observations
FROM food_prices
GROUP BY commodity
ORDER BY total_observations DESC
LIMIT 10;


-- QUERY 2: Identify commodities with the highest average prices
-- Comparisons retain measurement unit and price type.

SELECT
    commodity,
    unit,
    pricetype,
    COUNT(*) AS total_observations,
    ROUND(AVG(usdprice), 2) AS average_price_usd
FROM food_prices
GROUP BY commodity, unit, pricetype
HAVING COUNT(*) >= 20
ORDER BY average_price_usd DESC
LIMIT 15;


-- QUERY 3: Compare retail and wholesale prices
-- Focus on Beans, Maize and Spinach measured in KG.

SELECT
    commodity,
    pricetype,
    COUNT(*) AS total_observations,
    ROUND(AVG(usdprice), 2) AS average_price_usd,
    ROUND(MIN(usdprice), 2) AS minimum_price_usd,
    ROUND(MAX(usdprice), 2) AS maximum_price_usd
FROM food_prices
WHERE commodity IN ('Beans', 'Maize', 'Spinach')
AND unit = 'KG'
GROUP BY commodity, pricetype
ORDER BY commodity, pricetype;


-- QUERY 4: Compare commodity prices across markets
-- JOIN food_prices with markets using market_id.

SELECT
    m.market,
    m.admin1,
    f.commodity,
    COUNT(*) AS total_observations,
    ROUND(AVG(f.usdprice), 2) AS average_price_usd
FROM food_prices AS f
JOIN markets AS m
    ON f.market_id = m.market_id
WHERE f.commodity IN ('Beans', 'Maize', 'Spinach')
AND f.unit = 'KG'
GROUP BY m.market, m.admin1, f.commodity
HAVING COUNT(*) >= 10
ORDER BY average_price_usd DESC
LIMIT 15;


-- QUERY 5: Rank markets by average Beans price
-- Uses a SQL window function.

WITH market_averages AS (
    SELECT
        market,
        admin1,
        COUNT(*) AS total_observations,
        AVG(usdprice) AS average_price_usd
    FROM food_prices
    WHERE commodity = 'Beans'
    AND unit = 'KG'
    GROUP BY market, admin1
    HAVING COUNT(*) >= 20
)
SELECT
    market,
    admin1,
    total_observations,
    ROUND(average_price_usd, 2) AS average_price_usd,
    RANK() OVER (
        ORDER BY average_price_usd DESC
    ) AS price_rank
FROM market_averages
ORDER BY price_rank
LIMIT 15;
