SELECT Description, SUM(Amount) AS revenue FROM transactions GROUP BY Description;
