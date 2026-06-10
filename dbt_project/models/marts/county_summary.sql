SELECT
    county,
    year,
    population,
    male,
    female,
    households,
    ROUND(female::numeric / NULLIF(male,0), 2) AS gender_ratio,
    ROUND(population::numeric / NULLIF(households,0), 2) AS avg_household_size
FROM {{ ref('stg_population') }}
ORDER BY county, year
