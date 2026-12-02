CREATE TABLE input (s VARCHAR);
INSERT INTO input VALUES (TRIM(readfile('input.txt'), char(10)));

CREATE TABLE prog (n INT);
INSERT INTO prog
SELECT value FROM json_each((
    SELECT
    '[' ||
    RTRIM(
        REPLACE(
            REPLACE(
                REPLACE(
                    REPLACE(
                        REPLACE(
                            REPLACE(input.s, 'v', '5,'),
                            'b', '4,'
                        ),
                        'g', '3,'
                    ),
                    'y', '2,'
                ),
                'o', '1,'
            ),
            'r', '6,'  -- not 0!
        ),
        ','
    ) ||
    ']'
    FROM input
))
ORDER BY value DESC;

SELECT SUM(
    CASE
        WHEN prog.n > prev.n
        THEN prog.n - prev.n
        ELSE 6 - prev.n + prog.n
    END
)
FROM prog
LEFT OUTER JOIN
    (SELECT 0 ROWID, 0 n UNION SELECT ROWID, n FROM prog) prev
    ON prog.ROWID = prev.ROWID + 1;
