import csv
import json
from pathlib import Path
from collections import defaultdict, Counter

import plotly.graph_objects as go


# --------------------------------------------------
# 1. Project paths
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "clean"
REPORTS_DIR = BASE_DIR / "reports"
CHARTS_DIR = REPORTS_DIR / "charts"

REPORTS_DIR.mkdir(parents=True, exist_ok=True)
CHARTS_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. Read CSV files using Python standard library
# --------------------------------------------------

def read_csv(filename):
    with (DATA_DIR / filename).open(
        "r", newline="", encoding="utf-8-sig"
    ) as file:
        return list(csv.DictReader(file))


sales = read_csv("sales.csv")
products = read_csv("products.csv")
regions = read_csv("regions.csv")
returns = read_csv("returns.csv")

product_lookup = {p["product_id"]: p for p in products}
region_lookup = {r["region_id"]: r for r in regions}


# --------------------------------------------------
# 3. Calculate sales metrics
# --------------------------------------------------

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


# --------------------------------------------------
# 4. Calculate return metrics
# --------------------------------------------------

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


# --------------------------------------------------
# 5. Save KPI JSON
# --------------------------------------------------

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

with (REPORTS_DIR / "kpis.json").open("w", encoding="utf-8") as file:
    json.dump(kpis, file, indent=4)


# --------------------------------------------------
# 6. Reusable chart functions
# --------------------------------------------------

def save_chart(fig, filename):
    fig.update_layout(
        template="plotly_white",
        title_x=0.5,
        font=dict(family="Arial", size=13),
        width=1200,
        height=650,
        margin=dict(l=90, r=50, t=90, b=110)
    )

    fig.write_image(str(CHARTS_DIR / filename))
    print("Created:", filename)


def make_bar_chart(title, x_title, y_title, labels, values, filename,
                   horizontal=False, color="#2878B5"):

    if horizontal:
        trace = go.Bar(
            x=values,
            y=labels,
            orientation="h",
            marker_color=color,
            text=[f"{v:,.0f}" for v in values],
            textposition="auto"
        )
    else:
        trace = go.Bar(
            x=labels,
            y=values,
            marker_color=color,
            text=[f"{v:,.0f}" for v in values],
            textposition="auto"
        )

    fig = go.Figure(data=[trace])
    fig.update_layout(
        title=title,
        xaxis_title=x_title,
        yaxis_title=y_title
    )

    if horizontal:
        fig.update_layout(
            yaxis=dict(categoryorder="total ascending")
        )

    save_chart(fig, filename)


# --------------------------------------------------
# CHART 1: Monthly sales revenue trend
# --------------------------------------------------

months = sorted(monthly_revenue.keys())
revenues = [round(monthly_revenue[m], 2) for m in months]

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=months,
    y=revenues,
    mode="lines+markers",
    name="Revenue",
    line=dict(color="#2878B5", width=3)
))
fig.update_layout(
    title="1. Monthly Sales Revenue Trend",
    xaxis_title="Month",
    yaxis_title="Revenue (INR)"
)
fig.update_xaxes(tickangle=-45)
save_chart(fig, "01_monthly_revenue_trend.png")


# --------------------------------------------------
# CHART 2: Monthly estimated gross profit
# --------------------------------------------------

profits = [round(monthly_profit[m], 2) for m in months]

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=months,
    y=profits,
    mode="lines+markers",
    name="Estimated Gross Profit",
    line=dict(color="#26966F", width=3)
))
fig.update_layout(
    title="2. Monthly Estimated Gross Profit Trend",
    xaxis_title="Month",
    yaxis_title="Estimated Gross Profit (INR)"
)
fig.update_xaxes(tickangle=-45)
save_chart(fig, "02_monthly_gross_profit.png")


# --------------------------------------------------
# CHART 3: Revenue by region
# --------------------------------------------------

items = sorted(region_revenue.items(), key=lambda x: x[1], reverse=True)

make_bar_chart(
    "3. Sales Revenue by Region",
    "Region",
    "Revenue (INR)",
    [x[0] for x in items],
    [round(x[1], 2) for x in items],
    "03_sales_by_region.png",
    color="#2878B5"
)


# --------------------------------------------------
# CHART 4: Revenue by product category
# --------------------------------------------------

items = sorted(category_revenue.items(), key=lambda x: x[1], reverse=True)

make_bar_chart(
    "4. Sales Revenue by Product Category",
    "Product Category",
    "Revenue (INR)",
    [x[0] for x in items],
    [round(x[1], 2) for x in items],
    "04_sales_by_category.png",
    color="#8A5CB5"
)


# --------------------------------------------------
# CHART 5: Top 10 products
# --------------------------------------------------

items = sorted(
    product_revenue.items(), key=lambda x: x[1], reverse=True
)[:10]

make_bar_chart(
    "5. Top 10 Products by Sales Revenue",
    "Revenue (INR)",
    "Product",
    [x[0] for x in items],
    [round(x[1], 2) for x in items],
    "05_top_10_products.png",
    horizontal=True,
    color="#D28B35"
)


# --------------------------------------------------
# CHART 6: Top 10 customers
# --------------------------------------------------

items = sorted(
    customer_revenue.items(), key=lambda x: x[1], reverse=True
)[:10]

make_bar_chart(
    "6. Top 10 Customers by Sales Revenue",
    "Revenue (INR)",
    "Customer ID",
    [x[0] for x in items],
    [round(x[1], 2) for x in items],
    "06_top_10_customers.png",
    horizontal=True,
    color="#26966F"
)


# --------------------------------------------------
# CHART 7: Revenue by payment method
# --------------------------------------------------

items = sorted(payment_revenue.items(), key=lambda x: x[1], reverse=True)

make_bar_chart(
    "7. Sales Revenue by Payment Method",
    "Payment Method",
    "Revenue (INR)",
    [x[0] for x in items],
    [round(x[1], 2) for x in items],
    "07_revenue_by_payment_method.png",
    color="#C45C78"
)


# --------------------------------------------------
# CHART 8: Return transactions by reason
# --------------------------------------------------

items = sorted(return_reasons.items(), key=lambda x: x[1], reverse=True)

make_bar_chart(
    "8. Return Transactions by Reason",
    "Return Reason",
    "Number of Transactions",
    [x[0] for x in items],
    list(x[1] for x in items),
    "08_returns_by_reason.png",
    color="#D28B35"
)


# --------------------------------------------------
# --------------------------------------------------
# CHART 9: Monthly sales revenue by region (HEATMAP)
# --------------------------------------------------

monthly_region = defaultdict(float)

for sale in sales:
    quantity = int(sale["quantity"])
    price = float(sale["unit_price"])
    discount = float(sale["discount_pct"])
    revenue = quantity * price * (1 - discount)

    month = sale["order_date"][:7]
    region = region_lookup[sale["region_id"]]["region_name"]
    monthly_region[(month, region)] += revenue

heatmap_months = sorted(monthly_revenue.keys())
heatmap_regions = sorted(region_revenue.keys())

heatmap_values = [
    [
        round(monthly_region.get((month, region), 0), 2)
        for month in heatmap_months
    ]
    for region in heatmap_regions
]

fig = go.Figure(data=go.Heatmap(
    z=heatmap_values,
    x=heatmap_months,
    y=heatmap_regions,
    colorscale="YlGnBu",
    colorbar=dict(title="Revenue (INR)")
))
fig.update_layout(
    title="9. Monthly Sales Revenue by Region - Heatmap",
    xaxis_title="Month",
    yaxis_title="Region"
)
fig.update_xaxes(tickangle=-45)
save_chart(fig, "09_monthly_revenue_region_heatmap.png")


# --------------------------------------------------
# CHART 10: Revenue share by category (PIE CHART)
# --------------------------------------------------

pie_items = sorted(
    category_revenue.items(),
    key=lambda x: x[1],
    reverse=True
)

fig = go.Figure(data=go.Pie(
    labels=[item[0] for item in pie_items],
    values=[round(item[1], 2) for item in pie_items],
    textinfo="label+percent",
    hovertemplate="%{label}<br>Revenue: ₹%{value:,.2f}<br>Share: %{percent}<extra></extra>"
))
fig.update_layout(
    title="10. Revenue Share by Product Category"
)
save_chart(fig, "10_revenue_share_category_pie.png")


# --------------------------------------------------
# CHART 11: Order value distribution (HISTOGRAM)
# --------------------------------------------------

order_revenue = defaultdict(float)

for sale in sales:
    quantity = int(sale["quantity"])
    price = float(sale["unit_price"])
    discount = float(sale["discount_pct"])
    revenue = quantity * price * (1 - discount)
    order_revenue[sale["order_id"]] += revenue

order_values = list(order_revenue.values())

fig = go.Figure(data=go.Histogram(
    x=order_values,
    nbinsx=30,
    marker_color="#2878B5",
    opacity=0.85,
    name="Orders"
))
fig.update_layout(
    title="11. Distribution of Order Values - Histogram",
    xaxis_title="Order Value (INR)",
    yaxis_title="Number of Orders",
    bargap=0.08
)
save_chart(fig, "11_order_value_histogram.png")


# --------------------------------------------------
# CHART 12: Order value density (KDE-STYLE PLOT)
# Gaussian kernel density estimation using
# Python standard library only.
# --------------------------------------------------

sorted_order_values = sorted(order_values)
sample_count = len(sorted_order_values)

if sample_count > 1:
    mean_value = sum(sorted_order_values) / sample_count

    variance = sum(
        (value - mean_value) ** 2
        for value in sorted_order_values
    ) / (sample_count - 1)

    standard_deviation = variance ** 0.5

    bandwidth = 1.06 * standard_deviation * (
        sample_count ** (-0.2)
    )

    if bandwidth <= 0:
        bandwidth = 1.0

    lower_bound = min(sorted_order_values) - 3 * bandwidth
    upper_bound = max(sorted_order_values) + 3 * bandwidth

    x_density = [
        lower_bound + (upper_bound - lower_bound) * i / 199
        for i in range(200)
    ]

    y_density = []

    for x_value in x_density:
        density = sum(
            2.718281828459045 ** (
                -0.5 * ((x_value - value) / bandwidth) ** 2
            )
            for value in sorted_order_values
        )

        density = density / (
            sample_count * bandwidth * (6.283185307179586 ** 0.5)
        )

        y_density.append(density)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=x_density,
        y=y_density,
        mode="lines",
        fill="tozeroy",
        name="Estimated Density",
        line=dict(color="#26966F", width=3)
    ))

    fig.update_layout(
        title="12. Order Value Distribution - KDE Density Plot",
        xaxis_title="Order Value (INR)",
        yaxis_title="Probability Density"
    )

    save_chart(fig, "12_order_value_kde_density.png")
else:
    print("KDE chart skipped: insufficient order values.")

# --------------------------------------------------
# CHART 13: Sales quantity vs revenue (SCATTERPLOT)
# --------------------------------------------------

scatter_quantities = []
scatter_revenues = []
scatter_discounts = []

for sale in sales:
    quantity = int(sale["quantity"])
    price = float(sale["unit_price"])
    discount = float(sale["discount_pct"])
    revenue = quantity * price * (1 - discount)

    scatter_quantities.append(quantity)
    scatter_revenues.append(round(revenue, 2))
    scatter_discounts.append(discount * 100)

fig = go.Figure(data=go.Scatter(
    x=scatter_quantities,
    y=scatter_revenues,
    mode="markers",
    marker=dict(
        size=8,
        color=scatter_discounts,
        colorscale="Viridis",
        showscale=True,
        colorbar=dict(title="Discount (%)"),
        opacity=0.7
    ),
    name="Sales Records",
    hovertemplate=(
        "Quantity: %{x}<br>"
        "Revenue: ₹%{y:,.2f}<br>"
        "Discount: %{marker.color:.1f}%"
        "<extra></extra>"
    )
))

fig.update_layout(
    title="13. Sales Quantity vs Revenue - Scatterplot",
    xaxis_title="Quantity Sold",
    yaxis_title="Discounted Sales Revenue (INR)"
)

save_chart(fig, "13_sales_quantity_revenue_scatterplot.png")

# 7. Display KPI results
# --------------------------------------------------

print("\n========== P9 KPI RESULTS ==========\n")

for key, value in kpis.items():
    print(f"{key}: {value}")

print("\nKPI file saved:", REPORTS_DIR / "kpis.json")
print("Charts folder:", CHARTS_DIR)
print("\nP9 analysis completed successfully.")
