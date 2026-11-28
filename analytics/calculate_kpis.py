import csv
from pathlib import Path
from collections import defaultdict, Counter


def read_csv(file_path):
    """Read a CSV file and return its rows as dictionaries."""
    with file_path.open("r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def calculate_kpis(base_dir=None):
    """
    Load cleaned project data and calculate sales and return KPIs.

    Returns a dictionary containing KPI values and grouped data
    required by the visualization module.
    """
    if base_dir is None:
        base_dir = Path(__file__).resolve().parent.parent
    else:
        base_dir = Path(base_dir)

    data_dir = base_dir / "data" / "clean"

    # Load cleaned CSV files
    sales = read_csv(data_dir / "sales.csv")
    products = read_csv(data_dir / "products.csv")
    regions = read_csv(data_dir / "regions.csv")
    returns = read_csv(data_dir / "returns.csv")

    product_lookup = {row["product_id"]: row for row in products}
    region_lookup = {row["region_id"]: row for row in regions}

    # Initialize sales metrics
    total_revenue = 0.0
    total_cogs = 0.0
    total_units_sold = 0
    order_ids = set()

    monthly_revenue = defaultdict(float)
    monthly_profit = defaultdict(float)
    region_revenue = defaultdict(float)
    category_revenue = defaultdict(float)
    product_revenue = defaultdict(float)
    customer_revenue = defaultdict(float)
    payment_revenue = defaultdict(float)

    # Calculate sales metrics
    for sale in sales:
        quantity = int(sale["quantity"])
        unit_price = float(sale["unit_price"])
        discount = float(sale["discount_pct"])

        revenue = quantity * unit_price * (1 - discount)

        product = product_lookup[sale["product_id"]]
        cost = quantity * float(product["unit_cost"])
        gross_profit = revenue - cost

        total_revenue += revenue
        total_cogs += cost
        total_units_sold += quantity
        order_ids.add(sale["order_id"])

        month = sale["order_date"][:7]
        monthly_revenue[month] += revenue
        monthly_profit[month] += gross_profit

        region = region_lookup[sale["region_id"]]["region_name"]
        region_revenue[region] += revenue

        category_revenue[product["category"]] += revenue
        product_revenue[product["product_name"]] += revenue
        customer_revenue[sale["customer_id"]] += revenue
        payment_revenue[sale["payment_method"]] += revenue

    estimated_gross_profit = total_revenue - total_cogs

    gross_profit_margin = (
        estimated_gross_profit / total_revenue * 100
        if total_revenue else 0
    )

    # Calculate return metrics
    total_return_transactions = len(returns)

    total_units_returned = sum(
        int(row["return_quantity"]) for row in returns
    )

    total_refund_amount = sum(
        float(row["refund_amount"]) for row in returns
    )

    return_rate = (
        total_units_returned / total_units_sold * 100
        if total_units_sold else 0
    )

    return_reasons = Counter(
        row["return_reason"] for row in returns
    )

    # Prepare KPI summary
    kpis = {
        "total_sales_records": len(sales),
        "total_revenue_inr": round(total_revenue, 2),
        "total_orders": len(order_ids),
        "total_units_sold": total_units_sold,
        "estimated_cogs_inr": round(total_cogs, 2),
        "estimated_gross_profit_inr": round(estimated_gross_profit, 2),
        "gross_profit_margin_pct": round(gross_profit_margin, 2),
        "total_return_transactions": total_return_transactions,
        "total_units_returned": total_units_returned,
        "total_refund_amount_inr": round(total_refund_amount, 2),
        "return_rate_pct": round(return_rate, 2)
    }

    # Return metrics and grouped data for chart generation
    return {
        "kpis": kpis,
        "sales": sales,
        "returns": returns,
        "monthly_revenue": monthly_revenue,
        "monthly_profit": monthly_profit,
        "region_revenue": region_revenue,
        "category_revenue": category_revenue,
        "product_revenue": product_revenue,
        "customer_revenue": customer_revenue,
        "payment_revenue": payment_revenue,
        "return_reasons": return_reasons,
        "product_lookup": product_lookup,
        "region_lookup": region_lookup
    }
