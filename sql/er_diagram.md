# P7 – Entity Relationship Diagram

```mermaid
erDiagram
    DIM_REGIONS ||--o{ DIM_CUSTOMERS : contains
    DIM_REGIONS ||--o{ FACT_SALES : records
    DIM_CUSTOMERS ||--o{ FACT_SALES : places
    DIM_PRODUCTS ||--o{ FACT_SALES : includes
    DIM_DATE ||--o{ FACT_SALES : dates
    FACT_SALES ||--o{ FACT_RETURNS : has
    DIM_DATE ||--o{ FACT_RETURNS : dates

    DIM_REGIONS {
        TEXT region_id PK
        TEXT region_name
        TEXT region_manager
    }

    DIM_CUSTOMERS {
        TEXT customer_id PK
        TEXT customer_name
        TEXT segment
        TEXT region_id FK
    }

    DIM_PRODUCTS {
        TEXT product_id PK
        TEXT product_name
        TEXT category
        REAL unit_cost
        REAL list_price
    }

    DIM_DATE {
        INTEGER date_key PK
        TEXT full_date
        INTEGER year
        INTEGER quarter
        INTEGER month
    }

    FACT_SALES {
        TEXT sales_id PK
        TEXT order_id
        INTEGER date_key FK
        TEXT customer_id FK
        TEXT product_id FK
        TEXT region_id FK
        INTEGER quantity
        REAL unit_price
        REAL discount_pct
    }

    FACT_RETURNS {
        TEXT return_id PK
        TEXT sales_id FK
        INTEGER return_date_key FK
        INTEGER return_quantity
        REAL refund_amount
    }
```
