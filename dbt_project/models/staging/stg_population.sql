SELECT
    INITCAP(TRIM(county)) AS county,
    year,
    population,
    male,
    female,
    households
FROM raw_population
WHERE population > 0
