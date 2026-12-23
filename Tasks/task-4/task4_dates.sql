-- DSA0505 Task 4 | Gourav Sharma | 192424388
-- Run: sqlite3 < task4_dates.sql
.mode csv
.import dates.csv raw
CREATE TABLE clean AS
WITH p AS (
  SELECT CAST(id AS INTEGER) AS id, raw_date,
  CASE
    WHEN raw_date GLOB '[0-9][0-9][0-9][0-9][-/][0-9][0-9][-/][0-9][0-9]'
      THEN replace(raw_date,'/','-')
    WHEN raw_date GLOB '[0-9][0-9][-/][0-9][0-9][-/][0-9][0-9][0-9][0-9]'
      THEN substr(raw_date,7,4)||'-'||substr(raw_date,4,2)||'-'||substr(raw_date,1,2)
    WHEN raw_date GLOB '[0-9][0-9] [A-Z][a-z][a-z] [0-9][0-9][0-9][0-9]'
      AND instr('JanFebMarAprMayJunJulAugSepOctNovDec', substr(raw_date,4,3)) % 3 = 1
      THEN substr(raw_date,8,4)||'-'||
        printf('%02d',(instr('JanFebMarAprMayJunJulAugSepOctNovDec', substr(raw_date,4,3))+2)/3)
        ||'-'||substr(raw_date,1,2)
  END AS iso
  FROM raw
)
-- date(x,'+0 days') rolls 31 Feb into March, so a mismatch means invalid
SELECT id, raw_date, CASE WHEN date(iso,'+0 days') = iso THEN iso ELSE '' END AS iso_date FROM p;
.headers on
.output clean_sqlite.csv
SELECT * FROM clean ORDER BY id;
.output stdout
.mode box
SELECT count(*) AS total, sum(iso_date<>'') AS parsed, sum(iso_date='') AS unparseable FROM clean;
