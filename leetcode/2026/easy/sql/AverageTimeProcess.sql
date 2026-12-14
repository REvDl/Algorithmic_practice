WITH calc AS (
  SELECT
  machine_id,
  SUM(CASE WHEN activity_type = 'start' THEN timestamp ELSE NULL END) AS sum_start,
  SUM(CASE WHEN activity_type = 'end' THEN timestamp ELSE NULL END) AS sum_end,
  COUNT(activity_type) / 2 AS count_activity
  FROM Activity
  GROUP BY machine_id
)
SELECT machine_id, ROUND((sum_end - sum_start) / count_activity, 3) AS processing_time
FROM calc;
