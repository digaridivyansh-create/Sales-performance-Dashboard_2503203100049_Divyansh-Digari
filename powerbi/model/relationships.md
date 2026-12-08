\# Power BI Data Model Relationships

\## Sales Performance Dashboard



The Power BI project uses a relational data model connecting sales, customers, products, regions, returns, and the DateTable.



\## 1. Model Tables



| Table | Records | Purpose |

|---|---:|---|

| sales | 2,994 | Sales transactions |

| customers | 500 | Customer details |

| products | 60 | Product details |

| regions | 5 | Regional information |

| returns | 300 | Return transactions |

| DateTable | Dynamic | Date-based analysis |



\## 2. Relationships



| One-side table | Many-side table | Relationship | Status |

|---|---|---|---|

| customers | sales | One-to-Many | Active |

| products | sales | One-to-Many | Active |

| regions | sales | One-to-Many | Active |

| regions | customers | One-to-Many | Inactive |

| sales | returns | One-to-One | Active |

| DateTable | sales | One-to-Many | Active |

| DateTable | returns | One-to-Many | Inactive |



\## 3. Relationship Details



\- `sales\[customer\_id]` connects sales transactions to customers.

\- `sales\[product\_id]` connects transactions to products.

\- `sales\[region\_id]` connects transactions to regions.

\- `customers\[region\_id]` connects customers to regions through an inactive relationship.

\- `returns\[sales\_id]` connects return records to sales transactions.

\- `sales\[order\_date]` connects sales transactions to DateTable.

\- `returns\[return\_date]` connects return transactions to DateTable through an inactive relationship.



\## 4. Model Design



The model follows a star-schema-oriented design:



\- Sales is the central transaction table.

\- Customers, products, and regions provide descriptive dimensions.

\- DateTable supports time-based analysis.

\- Returns stores information about returned sales transactions.



\## 5. Important Notes



\- The inactive DateTable-to-returns relationship is activated in the Refunds by Return Date measure using USERELATIONSHIP.

\- The customer-to-region relationship is inactive in the current model.

\- The active sales-to-region relationship supports regional sales reporting.

\- Relationship configuration supports filtering and analysis across the report pages.
