SELECT Merchant, SUM(Amount) AS revenue FROM transactions GROUP BY Merchant ORDER BY revenue DESC LIMIT 20;
