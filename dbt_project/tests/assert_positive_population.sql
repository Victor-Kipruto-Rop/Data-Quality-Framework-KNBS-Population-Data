SELECT * FROM {{ ref('stg_population') }}
WHERE population <= 0
