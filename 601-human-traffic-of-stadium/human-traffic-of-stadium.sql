WITH filtered_stadium AS (
    SELECT id, visit_date, people
    FROM Stadium
    WHERE people >= 100
),
numbered_stadium AS (
    SELECT 
        id, 
        visit_date, 
        people,
        id - ROW_NUMBER() OVER (ORDER BY id) AS grp
    FROM filtered_stadium
)
SELECT id, visit_date, people
FROM numbered_stadium
WHERE grp IN (
    SELECT grp 
    FROM numbered_stadium 
    GROUP BY grp 
    HAVING COUNT(*) >= 3
)
ORDER BY visit_date ASC;