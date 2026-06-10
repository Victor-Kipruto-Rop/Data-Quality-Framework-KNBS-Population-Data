SELECT * FROM {{ ref('stg_population') }}
WHERE county IS NULL OR year IS NULL OR population IS NULL
