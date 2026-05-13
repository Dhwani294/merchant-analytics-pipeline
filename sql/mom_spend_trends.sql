SELECT Merchant, Month, SUM(Amount) AS spend FROM transactions GROUP BY Merchant, Month;
