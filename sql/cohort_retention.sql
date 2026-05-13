SELECT CustomerID, MIN(substr(InvoiceDate,1,7)) AS cohort FROM transactions GROUP BY CustomerID;
