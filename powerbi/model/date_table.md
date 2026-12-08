\# Power BI Date Table

\## Sales Performance Dashboard



The DateTable is used for time-based analysis and filtering in the Power BI report.



\### 1. Date Table DAX



```dax

DateTable =

ADDCOLUMNS(

&#x20;   CALENDAR(

&#x20;       MIN(sales\[order\_date]),

&#x20;       MAX(sales\[order\_date])

&#x20;   ),

&#x20;   "Year", YEAR(\[Date]),

&#x20;   "Month Number", MONTH(\[Date]),

&#x20;   "Month", FORMAT(\[Date], "MMM"),

&#x20;   "Year Month", FORMAT(\[Date], "YYYY-MM"),

&#x20;   "Quarter", "Q" \& FORMAT(\[Date], "Q")

)

```



\### 2. Date Table Columns



| Column | Description |

|---|---|

| Date | Individual calendar date |

| Year | Calendar year |

| Month Number | Numeric month |

| Month | Three-letter month name |

| Year Month | Year and month combination |

| Quarter | Calendar quarter |



\### 3. Configuration



\- Date table name: `DateTable`

\- Date column: `Date`

\- Marked as the official date table in Power BI.

\- Date range is based on the minimum and maximum sales order dates.

\- Active relationship: DateTable\[Date] to sales\[order\_date].

\- Inactive relationship: DateTable\[Date] to returns\[return\_date].



\### 4. Purpose



The DateTable supports:



\- Year-wise sales analysis.

\- Monthly revenue trends.

\- Quarterly performance analysis.

\- Date-based report filtering.

\- Return-date refund analysis using USERELATIONSHIP.
