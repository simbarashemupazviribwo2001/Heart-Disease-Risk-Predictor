-- ============================================================
-- Heart Disease Dataset — SQL Exploration
-- Database: heart_disease_database  |  Table: `heart disease`
--
-- Exploratory queries run directly in MySQL before the dataset
-- was pulled into Python for modelling. Key figures here (disease
-- rate, average age/BP/cholesterol/BMI/glucose by outcome, missing
-- value counts) match the later pandas analysis exactly — a cross
-- check that the data wasn't altered in transit.
-- ============================================================

USE heart_disease_database;

-- ------------------------------------------------------------
-- 1. Table overview
-- ------------------------------------------------------------
SHOW TABLES;

SELECT *
FROM `heart disease`
LIMIT 5;

DESCRIBE `heart disease`;

SHOW COLUMNS
FROM `heart disease`;

-- ------------------------------------------------------------
-- 2. Row counts & class balance
-- ------------------------------------------------------------

-- Count rows
SELECT COUNT(*) AS total_patients
FROM `heart disease`;

-- Count heart disease cases
SELECT
    TenYearCHD,
    COUNT(*) AS patients
FROM `heart disease`
GROUP BY TenYearCHD;

-- Heart disease rate (%)
SELECT
    ROUND(
        100.0 *
        SUM(CASE WHEN TenYearCHD = 1 THEN 1 ELSE 0 END)
        / COUNT(*),
    2) AS disease_rate
FROM `heart disease`;

-- ------------------------------------------------------------
-- 3. Risk factor breakdowns
-- ------------------------------------------------------------

-- Does smoking increase risk?
SELECT
    currentSmoker,
    COUNT(*) AS patients,
    ROUND(100.0 * AVG(TenYearCHD), 2) AS disease_rate
FROM `heart disease`
GROUP BY currentSmoker;

-- Age by outcome
SELECT
    TenYearCHD,
    ROUND(AVG(age), 2) AS average_age
FROM `heart disease`
GROUP BY TenYearCHD;

-- Blood pressure by outcome
SELECT
    TenYearCHD,
    ROUND(AVG(sysBP), 2) AS average_sysBP
FROM `heart disease`
GROUP BY TenYearCHD;

-- Diabetes
SELECT
    diabetes,
    COUNT(*) AS patients,
    ROUND(100.0 * AVG(TenYearCHD), 2) AS disease_rate
FROM `heart disease`
GROUP BY diabetes;

-- Hypertension
SELECT
    prevalentHyp,
    COUNT(*) AS patients,
    ROUND(100 * AVG(TenYearCHD), 2) AS disease_rate
FROM `heart disease`
GROUP BY prevalentHyp;

-- Gender
SELECT
    male,
    COUNT(*) AS patients,
    ROUND(100 * AVG(TenYearCHD), 2) AS disease_rate
FROM `heart disease`
GROUP BY male;

-- Stroke history
SELECT
    prevalentStroke,
    COUNT(*) AS patients,
    ROUND(100 * AVG(TenYearCHD), 2) AS disease_rate
FROM `heart disease`
GROUP BY prevalentStroke;

-- Cholesterol by outcome
SELECT
    TenYearCHD,
    ROUND(AVG(totChol), 2) AS avg_cholesterol
FROM `heart disease`
GROUP BY TenYearCHD;

-- BMI by outcome
SELECT
    TenYearCHD,
    ROUND(AVG(BMI), 2) AS avg_bmi
FROM `heart disease`
GROUP BY TenYearCHD;

-- Glucose by outcome
SELECT
    TenYearCHD,
    ROUND(AVG(glucose), 2) AS avg_glucose
FROM `heart disease`
GROUP BY TenYearCHD;

-- ------------------------------------------------------------
-- 4. Missing value checks
-- ------------------------------------------------------------
SELECT COUNT(*) - COUNT(cigsPerDay) AS missing_cigsPerDay FROM `heart disease`;
SELECT COUNT(*) - COUNT(BMI)        AS missing_BMI        FROM `heart disease`;
SELECT COUNT(*) - COUNT(glucose)    AS missing_glucose     FROM `heart disease`;
SELECT COUNT(*) - COUNT(totChol)    AS missing_totChol     FROM `heart disease`;
SELECT COUNT(*) - COUNT(BPMeds)     AS missing_BPMeds      FROM `heart disease`;

-- ------------------------------------------------------------
-- 5. Reusable view
-- ------------------------------------------------------------
CREATE VIEW disease_summary AS
SELECT
    TenYearCHD,
    COUNT(*) AS patients,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM `heart disease`),
    2) AS percentage
FROM `heart disease`
GROUP BY TenYearCHD;

SELECT *
FROM disease_summary;

Add SQL exploration script
