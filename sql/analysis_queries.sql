SELECT city, ROUND(AVG(rental_yield)*100,2) AS rental_yield_pct FROM housing_market GROUP BY city ORDER BY rental_yield_pct DESC;
SELECT city, ROUND(AVG(appreciation_rate)*100,2) AS appreciation_pct FROM housing_market GROUP BY city ORDER BY appreciation_pct DESC;
SELECT city, ROUND(AVG(price)/AVG(median_income),2) AS price_to_income FROM housing_market GROUP BY city ORDER BY price_to_income;
