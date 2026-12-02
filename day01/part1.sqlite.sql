CREATE TABLE input (s VARCHAR);
INSERT INTO input VALUES (TRIM(readfile('input.txt'), char(10)));

CREATE TABLE nums (n INT);
INSERT INTO nums
SELECT value FROM json_each((
    SELECT '[' || REPLACE(s, char(10), ',') || ']' FROM input
));

CREATE TABLE tosum (n INT);
INSERT INTO tosum
SELECT n FROM (SELECT n, COUNT(1) AS ct FROM nums GROUP BY n)
ORDER BY ct DESC
LIMIT 3;

WITH RECURSIVE nn (acc, i) AS (
    SELECT 1, 0
    UNION ALL
    SELECT
        nn.acc * (SELECT n FROM tosum WHERE tosum.ROWID = nn.i + 1),
        nn.i + 1
    FROM nn
    WHERE nn.i < 3
)
SELECT MAX(nn.acc) FROM nn;
