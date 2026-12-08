\# Power BI DAX Measures

\## Sales Performance Dashboard



This document contains the DAX measures and calculated column used in the Power BI Sales Performance Dashboard.



\## 1. Sales KPIs



\### Total Revenue

```dax

Total Revenue =

SUMX(

&#x20;   sales,

&#x20;   sales\[quantity] \*

&#x20;   sales\[unit\_price] \*

&#x20;   (1 - sales\[discount\_pct] / 100)

)

```



\### Total Orders

```dax

Total Orders =

DISTINCTCOUNT(sales\[order\_id])

```



\### Units Sold

```dax

Units Sold =

SUM(sales\[quantity])

```



\### Average Order Value

```dax

Average Order Value =

DIVIDE(

&#x20;   \[Total Revenue],

&#x20;   \[Total Orders],

&#x20;   0

)

```



\### Average Discount %

```dax

Average Discount % =

AVERAGE(sales\[discount\_pct]) / 100

```



\## 2. Profitability Measures



\### Estimated COGS

```dax

Estimated COGS =

SUMX(

&#x20;   sales,

&#x20;   sales\[quantity] \*

&#x20;   RELATED(products\[unit\_cost])

)

```



\### Estimated Gross Profit

```dax

Estimated Gross Profit =

\[Total Revenue] - \[Estimated COGS]

```



\### Gross Profit Margin %

```dax

Gross Profit Margin % =

DIVIDE(

&#x20;   \[Estimated Gross Profit],

&#x20;   \[Total Revenue],

&#x20;   0

)

```



\## 3. Returns Measures



\### Return Transactions

```dax

Return Transactions =

COUNTROWS(returns)

```



\### Units Returned

```dax

Units Returned =

SUM(returns\[return\_quantity])

```



\### Total Refunds

```dax

Total Refunds =

SUM(returns\[refund\_amount])

```



\### Return Rate %

```dax

Return Rate % =

DIVIDE(

&#x20;   \[Units Returned],

&#x20;   \[Units Sold],

&#x20;   0

)

```



\### Refunds by Return Date

```dax

Refunds by Return Date =

CALCULATE(

&#x20;   \[Total Refunds],

&#x20;   USERELATIONSHIP(

&#x20;       DateTable\[Date],

&#x20;       returns\[return\_date]

&#x20;   )

)

```



\## 4. Calculated Column



\### Discount Band



Create this as a calculated column in the sales table, not as a measure.



```dax

Discount Band =

SWITCH(

&#x20;   TRUE(),

&#x20;   sales\[discount\_pct] = 0, "No Discount",

&#x20;   sales\[discount\_pct] <= 10, "1-10%",

&#x20;   sales\[discount\_pct] <= 25, "11-25%",

&#x20;   sales\[discount\_pct] <= 50, "26-50%",

&#x20;   "Above 50%"

)

```



\## 5. Formatting



| Measure | Format |

|---|---|

| Total Revenue | Currency (INR) |

| Estimated COGS | Currency (INR) |

| Estimated Gross Profit | Currency (INR) |

| Total Refunds | Currency (INR) |

| Refunds by Return Date | Currency (INR) |

| Average Order Value | Currency (INR) |

| Gross Profit Margin % | Percentage |

| Return Rate % | Percentage |

| Average Discount % | Percentage |

| Total Orders | Whole number |

| Units Sold | Whole number |

| Units Returned | Whole number |

| Return Transactions | Whole number |



\## 6. Model Notes



\- Revenue is calculated after applying the discount percentage.

\- Estimated COGS uses the related product unit cost.

\- Gross profit equals revenue minus estimated COGS.

\- Return Rate compares units returned with units sold.

\- Refunds by Return Date activates the inactive date relationship using USERELATIONSHIP.

\- Discount Band is a calculated column used for discount analysis and filtering.

\- Measures respond to the report's filter context and slicers.
