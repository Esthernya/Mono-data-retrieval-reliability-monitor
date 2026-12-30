SELECT *
FROM retrieval_attempts
LIMIT 10;

SELECT
    attempt_id,
    account_ref,
    institution_ref,
    attempted_at,
    data_status
FROM retrieval_attempts
WHERE data_status = 'FAILED'
LIMIT 20;

SELECT
    attempt_id,
    account_ref,
    institution_ref,
    attempted_at,
    data_status
FROM retrieval_attempts
WHERE data_status IN ('FAILED', 'UNAVAILABLE', 'PARTIAL')
LIMIT 20;

SELECT
    attempt_id,
    account_ref,
    institution_ref,
    attempted_at,
    data_status
FROM retrieval_attempts
ORDER BY attempted_at DESC
LIMIT 20;

SELECT
    data_status,
    COUNT(*) AS total_attempts
FROM retrieval_attempts
GROUP BY data_status
ORDER BY total_attempts DESC;

SELECT
    institution_ref,
    COUNT(*) AS total_attempts
FROM retrieval_attempts
GROUP BY institution_ref
ORDER BY total_attempts DESC;

SELECT
    institution_ref,
    COUNT(*) AS problem_attempts
FROM retrieval_attempts
WHERE data_status IN ('FAILED', 'PARTIAL', 'UNAVAILABLE')
GROUP BY institution_ref
ORDER BY problem_attempts DESC;

SELECT
    institution_ref,
    COUNT(*) AS total_attempts,
    SUM(
        CASE
            WHEN data_status IN ('FAILED', 'PARTIAL', 'UNAVAILABLE')
            THEN 1
            ELSE 0
        END
    ) AS problem_attempts,
    ROUND(
        100.0 * SUM(
            CASE
                WHEN data_status IN ('FAILED', 'PARTIAL', 'UNAVAILABLE')
                THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS problem_rate_pct
FROM retrieval_attempts
GROUP BY institution_ref
ORDER BY problem_rate_pct DESC;

SELECT
    institution_ref,
    COUNT(*) AS total_attempts,
    SUM(
        CASE
            WHEN data_status IN ('FAILED', 'PARTIAL', 'UNAVAILABLE')
            THEN 1
            ELSE 0
        END
    ) AS problem_attempts
FROM retrieval_attempts
GROUP BY institution_ref
HAVING problem_attempts >= 450
ORDER BY problem_attempts DESC;

SELECT
    institution_ref,
    COUNT(*) AS failed_attempts,
    COUNT(DISTINCT account_ref) AS affected_accounts
FROM retrieval_attempts
WHERE data_status = 'FAILED'
GROUP BY institution_ref
ORDER BY failed_attempts DESC;

SELECT
    institution_ref,
    COUNT(*) AS partial_attempts,
    COUNT(DISTINCT account_ref) AS affected_accounts,
    ROUND(
        100.0 * COUNT(*) /
        (SELECT COUNT(*)
         FROM retrieval_attempts AS r2
         WHERE r2.institution_ref = r1.institution_ref),
        2
    ) AS partial_rate_pct
FROM retrieval_attempts AS r1
WHERE data_status = 'PARTIAL'
GROUP BY institution_ref
ORDER BY partial_rate_pct DESC;

SELECT
    strftime('%Y-%m', attempted_at) AS month,
    institution_ref,
    COUNT(*) AS total_attempts,
    SUM(
        CASE
            WHEN data_status IN ('FAILED', 'PARTIAL', 'UNAVAILABLE')
            THEN 1
            ELSE 0
        END
    ) AS problem_attempts,
    ROUND(
        100.0 * SUM(
            CASE
                WHEN data_status IN ('FAILED', 'PARTIAL', 'UNAVAILABLE')
                THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS problem_rate_pct
FROM retrieval_attempts
GROUP BY month, institution_ref
ORDER BY month, institution_ref;

SELECT
    strftime('%Y-%m', attempted_at) AS month,
    COUNT(*) AS total_attempts,
    SUM(
        CASE
            WHEN data_status IN ('FAILED', 'PARTIAL', 'UNAVAILABLE')
            THEN 1
            ELSE 0
        END
    ) AS problem_attempts,
    ROUND(
        100.0 * SUM(
            CASE
                WHEN data_status IN ('FAILED', 'PARTIAL', 'UNAVAILABLE')
                THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS problem_rate_pct
FROM retrieval_attempts
WHERE institution_ref = 'INST004'
GROUP BY month
ORDER BY month;