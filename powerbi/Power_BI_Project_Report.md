**SALES PERFORMANCE DASHBOARD**

**Detailed Project Report**

**B.Tech -- Second Year Project**

**1. Introduction**

The Sales Performance Dashboard is a business intelligence project
developed using Microsoft Power BI. The purpose of this project is to
analyse sales performance, revenue generation, profitability, regional
performance, product performance, customer behaviour, returns and
discounts through interactive visualisations.

The dashboard converts sales data into meaningful business information.
It enables users to monitor important performance indicators, identify
trends, compare business segments and understand areas that may require
attention.

The report is organised into three analytical pages:

1.  Sales Performance Dashboard and Overview

2.  Region & Product Analysis

3.  Returns & Discounts Analysis

**2. Project Objectives**

The main objectives are:

- Analyse total revenue and order performance.

- Monitor units sold and estimated gross profit.

- Calculate and evaluate gross profit margin.

- Compare revenue across different geographical regions.

- Identify top-performing products and customers.

- Analyse monthly revenue trends.

- Examine product returns and their reasons.

- Monitor refunds and return rates.

- Understand revenue distribution across discount bands.

- Provide interactive filters for flexible analysis.

**3. Tools and Technologies Used**

  -------------------------------------------------------
  **Tool**               **Purpose**
  ---------------------- --------------------------------
  Microsoft Power BI     Dashboard development and
  Desktop                visualisation

  Power Query            Data import and preparation

  DAX                    Measures and calculated columns

  CSV files              Source data storage

  Data Model             Relationships between tables

  Microsoft Word         Project documentation
  -------------------------------------------------------

**4. Dataset Description**

The project uses structured sales-related datasets.

  ------------------------------
  **Dataset**   **Number of
                Records**
  ------------- ----------------
  Customers     500

  Products      60

  Regions       5

  Sales         2,994

  Returns       300
  ------------------------------

The datasets contain information about customers, products, geographical
regions, sales transactions and returned products.

**4.1 Customers Table**

Contains customer identifiers, customer names, customer segments, city,
state, region identifiers and signup dates.

**4.2 Products Table**

Contains product identifiers, product names, categories, subcategories,
unit costs and list prices.

**4.3 Regions Table**

Contains region identifiers, region names and regional managers.

**4.4 Sales Table**

Contains sales identifiers, order identifiers, order dates, customer and
product identifiers, region identifiers, quantities, unit prices,
discounts and payment methods.

**4.5 Returns Table**

Contains return identifiers, related sales identifiers, return dates,
return quantities, return reasons and refund amounts.

**5. Data Preparation and Modelling**

The datasets were cleaned and organised before being imported into Power
BI. Duplicate sales records and invalid records were handled during the
preparation stage. The clean datasets were then imported into the Power
BI data model.

A date table was created to support time-based analysis. Relationships
were established between sales, customers, products, regions, returns
and the date table.

The model supports analysis through shared dimensions such as customer,
product, region and date.

**6. Dashboard Page 1 -- Sales Performance Dashboard and Overview**

![](media/image1.png){width="6.268055555555556in"
height="5.374305555555556in"}

**6.1 Key Performance Indicators**

The first page presents the major sales indicators:

- **Total Revenue:** Approximately ₹247.73 million, as displayed in the
  supplied PDF.

- **Total Orders:** Approximately 1,000, as displayed in the KPI card.

- **Units Sold:** Approximately 13,000, as displayed in the KPI card.

- **Estimated Gross Profit:** Approximately ₹93.36 million, as displayed
  in the KPI card.

- **Gross Profit Margin:** 37.69%.

These values are reproduced from the supplied screenshot.

**6.2 Monthly Revenue Trend**

The line chart displays monthly revenue over the reporting period. It
helps identify changes in sales performance over time and makes it
easier to observe periods of higher or lower revenue.

**6.3 Revenue by Category**

The category chart presents the contribution of product categories to
total revenue. The categories include:

- Clothing

- Furniture

- Office Supplies

- Electronics

- Home & Kitchen

This visual helps compare category-level revenue contributions.

**6.4 Revenue by Region**

The regional bar chart compares revenue across Central, East, West,
South and North. It provides a quick view of geographical sales
performance.

**6.5 Interactive Filters**

The page includes filters for region, category, customer segment and
payment method. These filters allow users to examine selected portions
of the sales data.

**7. Dashboard Page 2 -- Region & Product Analysis**

![](media/image2.png){width="6.268055555555556in"
height="6.179166666666666in"}

*Figure 2: Region & Product Analysis, showing monthly revenue by region,
regional sales performance map, revenue by region, top customers and top
products.*

**7.1 Monthly Revenue by Region**

A multi-series line chart compares monthly revenue across the five
regions. It helps users examine how regional sales change over time.

**7.2 Regional Sales Performance -- India**

The filled map visualises geographical sales performance using customer
state information and regional grouping. It provides a geographical
perspective on the distribution of sales.

**7.3 Revenue by Region**

A separate chart compares total revenue for the five regions. This makes
regional differences easier to identify.

**7.4 Top 10 Customers by Revenue**

The customer ranking chart identifies the ten customers with the highest
revenue contribution. It supports customer-level performance analysis.

**7.5 Top 10 Products by Revenue**

The product ranking chart highlights the ten products generating the
highest revenue. This helps identify products that contribute
significantly to sales.

**7.6 Interactive Filters**

The page provides region, category, customer segment and payment method
filters. These enable users to explore the product and regional data
from different perspectives.

**8. Dashboard Page 3 -- Returns & Discounts Analysis**

![](media/image3.png){width="6.268055555555556in"
height="4.573611111111111in"}

![](media/image4.png){width="6.268055555555556in"
height="1.5152777777777777in"}

*Figure 3: Returns & Discounts Analysis, showing return KPIs,
return-date filtering, returns by reason, refunds by return date,
category-wise returns, return distribution and revenue by discount
band.*

**8.1 Return Transactions**

The KPI card displays **300 return transactions**. It provides an
overall count of recorded return transactions.

**8.2 Units Returned**

The dashboard reports **793 units returned**. This indicates the total
quantity of products recorded as returned.

**8.3 Total Refunds**

The KPI card displays approximately **₹11.37 million** in total refunds.

**8.4 Return Rate**

The screenshot displays a return rate of **59.49%**. This is the value
displayed in the supplied PDF.

**8.5 Returns by Reason**

The bar chart compares return transactions across five reasons:

- Late Delivery

- Damaged Product

- Wrong Item

- Customer Changed Mind

- Product Not as Described

This analysis helps identify the most frequently recorded return
reasons.

**8.6 Refunds by Return Date**

The line chart displays refunds over time using the return date. It
helps users examine the timing and variation of refund amounts.

**8.7 Category-wise Returns**

The column chart compares return transactions across product categories.
It helps identify which categories have higher recorded return activity.

**8.8 Return Distribution by Reason**

The pie chart displays the proportion of return transactions associated
with each return reason. It complements the bar chart by presenting the
relative contribution of each reason.

**8.9 Revenue by Discount Band**

The chart compares revenue across discount bands, including No Discount
and 1--10% as visible in the supplied screenshot. It helps examine the
relationship between discount levels and revenue.

**8.10 Interactive Filters**

The page includes filters for return date, region, category, discount
band and return reason.

**9. Important DAX Measures**

The following DAX measures support the dashboard calculations.

**Total Revenue**

Total Revenue =

SUMX(

sales,

sales\[quantity\] \*

sales\[unit_price\] \*

(1 - sales\[discount_pct\] / 100)

)

**Total Orders**

Total Orders =

DISTINCTCOUNT(sales\[order_id\])

**Units Sold**

Units Sold =

SUM(sales\[quantity\])

**Estimated COGS**

Estimated COGS =

SUMX(

sales,

sales\[quantity\] \*

RELATED(products\[unit_cost\])

)

**Estimated Gross Profit**

Estimated Gross Profit =

\[Total Revenue\] - \[Estimated COGS\]

**Gross Profit Margin**

Gross Profit Margin % =

DIVIDE(

\[Estimated Gross Profit\],

\[Total Revenue\],

0

)

**Return Transactions**

Return Transactions =

COUNTROWS(returns)

**Units Returned**

Units Returned =

SUM(returns\[return_quantity\])

**Total Refunds**

Total Refunds =

SUM(returns\[refund_amount\])

**Return Rate**

Return Rate % =

DIVIDE(

\[Units Returned\],

\[Units Sold\],

0

)

**Refunds by Return Date**

Refunds by Return Date =

CALCULATE(

\[Total Refunds\],

USERELATIONSHIP(

DateTable\[Date\],

returns\[return_date\]

)

)

**Average Order Value**

Average Order Value =

DIVIDE(

\[Total Revenue\],

\[Total Orders\],

0

)

**10. Business Insights and Recommendations**

The dashboard provides several useful business insights that can support
management decisions.

**10.1 Revenue and Profitability**

The first page displays approximately ₹247.73 million in revenue and a
gross profit margin of 37.69%.

**Business insight:** Revenue and gross profit should be monitored
together. High revenue alone does not necessarily indicate strong
profitability.

**Recommendation:** Management can compare revenue and gross profit
across products, categories and regions to identify areas that
contribute strongly to both sales and profitability.

**10.2 Regional Performance**

The regional analysis compares sales across five regions and provides a
map-based view of geographical performance.

**Business insight:** Regional differences can help identify where sales
are concentrated and where performance may need additional attention.

**Recommendation:** Business teams can compare regional results and
consider targeted marketing, distribution and sales strategies for
individual regions.

**10.3 Product Performance**

The Top 10 Products chart identifies the products with the highest
revenue contribution.

**Business insight:** A small group of products may account for a
significant share of sales revenue.

**Recommendation:** Businesses can monitor the availability of
high-revenue products, study their sales trends and use product-level
performance to support inventory planning.

**10.4 Customer Performance**

The Top 10 Customers chart highlights customers with the highest revenue
contribution.

**Business insight:** Customer-level revenue analysis helps identify
valuable customers and understand where sales are concentrated.

**Recommendation:** Businesses can consider customer engagement
programmes, personalised offers and retention strategies for high-value
customers.

**10.5 Return Reasons**

The Returns by Reason chart and Return Distribution pie chart show the
reasons associated with product returns.

**Business insight:** Return reasons can help businesses identify
possible operational and customer-experience issues. For example,
damaged products may point towards packaging or handling concerns, while
late delivery may indicate delivery-process issues.

**Recommendation:** Management can investigate frequently occurring
return reasons and coordinate improvements with delivery, packaging,
product quality and customer service teams.

**10.6 Refund Monitoring**

The Refunds by Return Date chart shows how refund amounts change over
time.

**Business insight:** Tracking refunds by date can help businesses
monitor refund activity and understand when refund amounts are
increasing or decreasing.

**Recommendation:** Regular refund monitoring can support financial
planning and help identify unusual changes in refund activity.

**10.7 Discount Analysis**

Revenue by Discount Band compares revenue across different discount
levels.

**Business insight:** Discount analysis helps businesses understand the
revenue associated with different promotional levels. However, revenue
should be considered alongside profit to understand the actual benefit
of discounts.

**Recommendation:** Businesses can compare discount bands with gross
profit and sales volume before deciding which discount levels to use in
future promotions.

**10.8 Category-wise Returns**

The Category-wise Returns chart compares return transactions across
product categories.

**Business insight:** Category-level return analysis can highlight
product groups that deserve closer quality or customer-feedback review.

**Recommendation:** Businesses can investigate the products and
subcategories contributing to higher return activity and take corrective
action where appropriate.

**11. Overall Benefits of the Dashboard**

- Provides a consolidated view of sales performance.

- Reduces the effort required to analyse multiple datasets.

- Makes important business indicators easier to monitor.

- Supports regional and product comparisons.

- Helps identify high-revenue customers and products.

- Provides visibility into return reasons and refunds.

- Allows interactive filtering of report information.

- Supports data-driven business decisions.

- Presents business data in a visual and understandable format.

**12. Conclusion**

The Sales Performance Dashboard demonstrates how Microsoft Power BI can
be used to convert structured sales data into an interactive business
intelligence report.

The project combines sales overview, regional and product analysis, and
returns and discounts analysis in three connected report pages. Through
KPI cards, charts, maps and slicers, users can examine sales performance
from multiple perspectives.

The addition of business insights makes the dashboard useful not only
for viewing sales figures but also for understanding how the information
can support decisions involving profitability, regional performance,
product management, customer retention, returns and discount strategies.

The project demonstrates practical application of data preparation, data
modelling, DAX calculations and visualisation using Microsoft Power BI.

**Project Title:** Sales Performance Dashboard\
**Software:** Microsoft Power BI Desktop\
**Report Type:** Business Intelligence and Data Analytics Project\
**Visual Reference:** User-provided sales.pdf (3 pages)
