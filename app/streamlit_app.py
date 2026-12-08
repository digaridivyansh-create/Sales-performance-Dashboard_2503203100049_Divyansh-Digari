
import csv
import io
from pathlib import Path
from datetime import datetime
from collections import defaultdict, Counter

import streamlit as st
import plotly.graph_objects as go

# Prevent Plotly from loading blocked Pandas DLLs during chart validation.
# The dashboard uses standard-library CSV data, not Pandas.
import _plotly_utils.basevalidators as plotly_validators

_original_plotly_get_module = plotly_validators.get_module

def _plotly_get_module_without_pandas(name, *args, **kwargs):
    if name == "pandas":
        return None
    return _original_plotly_get_module(name, *args, **kwargs)

plotly_validators.get_module = _plotly_get_module_without_pandas


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "clean"

st.set_page_config(
    page_title="Sales Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

# White professional theme
st.markdown("""
<style>
    .block-container {padding-top: 1.5rem; padding-bottom: 2rem;}
    [data-testid="stMetric"] {
        background: #ffffff;
        border: 1px solid #dce5ef;
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 2px 7px rgba(20,50,80,.05);
    }
    [data-testid="stMetricLabel"] {color: #52657a;}
    h1, h2, h3 {color: #183b63;}
    div.stButton > button {
        border-radius: 8px;
        border: 1px solid #cbd8e6;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DATA HELPERS
# --------------------------------------------------
def read_csv(filename):
    path = DATA / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing data file: {path}")
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def number(value):
    try:
        return float(value or 0)
    except (ValueError, TypeError):
        return 0.0


def money(value):
    return f"₹{value:,.2f}"


@st.cache_data
def load_data():
    sales = read_csv("sales.csv")
    customers = {r["customer_id"]: r for r in read_csv("customers.csv")}
    products = {r["product_id"]: r for r in read_csv("products.csv")}
    regions = {r["region_id"]: r for r in read_csv("regions.csv")}
    returns = read_csv("returns.csv")

    rows = []
    for sale in sales:
        customer = customers.get(sale["customer_id"], {})
        product = products.get(sale["product_id"], {})
        region = regions.get(sale["region_id"], {})

        try:
            order_date = datetime.strptime(
                sale["order_date"], "%Y-%m-%d"
            ).date()
        except (ValueError, TypeError):
            continue

        quantity = number(sale["quantity"])
        price = number(sale["unit_price"])
        discount = number(sale["discount_pct"])
        cost = number(product.get("unit_cost"))

        revenue = quantity * price * (1 - discount / 100)

        row = dict(sale)
        row.update({
            "date": order_date,
            "quantity_num": quantity,
            "discount_num": discount,
            "revenue": revenue,
            "cost": quantity * cost,
            "profit": revenue - quantity * cost,
            "customer_name": customer.get("customer_name", "Unknown"),
            "segment": customer.get("segment", "Unknown"),
            "region_name": region.get("region_name", "Unknown"),
            "product_name": product.get("product_name", "Unknown"),
            "category": product.get("category", "Unknown"),
        })
        rows.append(row)

    return rows, returns


def aggregate(rows, key, value):
    result = defaultdict(float)
    for row in rows:
        result[row[key]] += number(row[value])
    return dict(result)


def chart_layout(fig, title, x_title="", y_title=""):
    fig.update_layout(
        title=title,
        xaxis_title=x_title,
        yaxis_title=y_title,
        template="plotly_white",
        height=390,
        margin=dict(l=25, r=25, t=65, b=35),
        hoverlabel=dict(bgcolor="white")
    )
    return fig


def export_csv(rows):
    output = io.StringIO()
    fields = [
        "sales_id", "order_id", "order_date", "customer_name",
        "product_name", "category", "region_name", "quantity",
        "unit_price", "discount_pct", "payment_method",
        "revenue", "cost", "profit"
    ]
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()

    for row in rows:
        export_row = dict(row)
        export_row["revenue"] = round(row["revenue"], 2)
        export_row["cost"] = round(row["cost"], 2)
        export_row["profit"] = round(row["profit"], 2)
        writer.writerow(export_row)

    return output.getvalue().encode("utf-8-sig")


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
st.title("Sales Performance Dashboard")
st.caption("Business intelligence | Sales, products, customers and returns")

try:
    sales, returns = load_data()
except Exception as error:
    st.error(f"Unable to load the cleaned CSV files: {error}")
    st.stop()

if not sales:
    st.error("No valid sales records were found.")
    st.stop()


# --------------------------------------------------
# SIDEBAR NAVIGATION AND FILTERS
# --------------------------------------------------
st.sidebar.title("Dashboard Menu")

page = st.sidebar.radio(
    "Navigate",
    ["Overview", "Sales Explorer", "Returns Analysis"],
    key="navigation"
)

st.sidebar.divider()
st.sidebar.subheader("Filters")

min_date = min(r["date"] for r in sales)
max_date = max(r["date"] for r in sales)


def options(field):
    return sorted({r[field] for r in sales if r[field]})


all_regions = options("region_name")
all_categories = options("category")
all_segments = options("segment")
all_payments = options("payment_method")

if st.sidebar.button("Reset All Filters", use_container_width=True):
    for key in [
        "date_filter", "region_filter", "category_filter",
        "segment_filter", "payment_filter", "search_sales"
    ]:
        st.session_state.pop(key, None)
    st.rerun()

if st.sidebar.button("Refresh Data", use_container_width=True):
    load_data.clear()
    st.rerun()

date_range = st.sidebar.date_input(
    "Order date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
    key="date_filter"
)

selected_regions = st.sidebar.multiselect(
    "Region", all_regions, default=all_regions, key="region_filter"
)
selected_categories = st.sidebar.multiselect(
    "Category", all_categories, default=all_categories,
    key="category_filter"
)
selected_segments = st.sidebar.multiselect(
    "Customer segment", all_segments, default=all_segments,
    key="segment_filter"
)
selected_payments = st.sidebar.multiselect(
    "Payment method", all_payments, default=all_payments,
    key="payment_filter"
)

if len(date_range) != 2:
    st.warning("Please select both a start date and an end date.")
    st.stop()

start_date, end_date = date_range

filtered = [
    r for r in sales
    if start_date <= r["date"] <= end_date
    and r["region_name"] in selected_regions
    and r["category"] in selected_categories
    and r["segment"] in selected_segments
    and r["payment_method"] in selected_payments
]

filtered_ids = {r["sales_id"] for r in filtered}
filtered_returns = [
    r for r in returns if r["sales_id"] in filtered_ids
]

st.sidebar.divider()
st.sidebar.caption(f"Records matching filters: {len(filtered):,}")
st.sidebar.caption(f"Source: data/clean/")


# --------------------------------------------------
# COMMON KPI VALUES
# --------------------------------------------------
revenue = sum(r["revenue"] for r in filtered)
orders = len({r["order_id"] for r in filtered})
units = sum(r["quantity_num"] for r in filtered)
profit = sum(r["profit"] for r in filtered)
margin = (profit / revenue * 100) if revenue else 0
refunds = sum(number(r.get("refund_amount")) for r in filtered_returns)


# --------------------------------------------------
# OVERVIEW PAGE
# --------------------------------------------------
if page == "Overview":
    st.subheader("Business Overview")

    if not filtered:
        st.warning("No records match your selected filters.")
        st.stop()

    st.caption(
        f"Showing {len(filtered):,} sales records from "
        f"{start_date} to {end_date}"
    )

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Total Revenue", money(revenue))
    k2.metric("Total Orders", f"{orders:,}")
    k3.metric("Units Sold", f"{units:,.0f}")
    k4.metric("Estimated Gross Profit", money(profit))

    st.caption(
        f"Estimated gross margin: {margin:.2f}% | "
        f"Refund amount: {money(refunds)}"
    )
    st.caption(
        "Gross profit is estimated as net sales revenue minus "
        "estimated product cost. It is not an audited financial measure."
    )

    st.download_button(
        "⬇ Download Filtered Sales CSV",
        data=export_csv(filtered),
        file_name="filtered_sales.csv",
        mime="text/csv",
        use_container_width=False
    )

    st.divider()
    st.subheader("Interactive Sales Charts")

    # 1. Monthly revenue
    monthly = defaultdict(float)
    for r in filtered:
        monthly[r["date"].strftime("%Y-%m")] += r["revenue"]

    fig1 = go.Figure(go.Scatter(
        x=sorted(monthly),
        y=[monthly[m] for m in sorted(monthly)],
        mode="lines+markers",
        line=dict(color="#2878B5", width=3),
        hovertemplate="%{x}<br>Revenue: ₹%{y:,.2f}<extra></extra>"
    ))
    chart_layout(fig1, "1. Monthly Revenue Trend", "Month", "Revenue (₹)")

    # 2. Region revenue
    region_data = aggregate(filtered, "region_name", "revenue")
    fig2 = go.Figure(go.Bar(
        x=list(region_data),
        y=list(region_data.values()),
        marker_color="#2878B5",
        hovertemplate="%{x}<br>₹%{y:,.2f}<extra></extra>"
    ))
    chart_layout(fig2, "2. Revenue by Region", "Region", "Revenue (₹)")

    # 3. Category revenue
    category_data = aggregate(filtered, "category", "revenue")
    fig3 = go.Figure(go.Pie(
        labels=list(category_data),
        values=list(category_data.values()),
        hole=0.45,
        hovertemplate="%{label}<br>₹%{value:,.2f}<extra></extra>"
    ))
    chart_layout(fig3, "3. Revenue by Category")

    # 4. Top products
    product_data = aggregate(filtered, "product_name", "revenue")
    top_products = sorted(
        product_data.items(), key=lambda x: x[1], reverse=True
    )[:10]
    fig4 = go.Figure(go.Bar(
        x=[x[1] for x in reversed(top_products)],
        y=[x[0] for x in reversed(top_products)],
        orientation="h",
        marker_color="#2878B5",
        hovertemplate="%{y}<br>₹%{x:,.2f}<extra></extra>"
    ))
    chart_layout(fig4, "4. Top 10 Products", "Revenue (₹)", "Product")

    # 5. Top customers
    customer_data = aggregate(filtered, "customer_name", "revenue")
    top_customers = sorted(
        customer_data.items(), key=lambda x: x[1], reverse=True
    )[:10]
    fig5 = go.Figure(go.Bar(
        x=[x[1] for x in reversed(top_customers)],
        y=[x[0] for x in reversed(top_customers)],
        orientation="h",
        marker_color="#249B78",
        hovertemplate="%{y}<br>₹%{x:,.2f}<extra></extra>"
    ))
    chart_layout(fig5, "5. Top 10 Customers", "Revenue (₹)", "Customer")

    # 6. Payment method revenue
    payment_data = aggregate(filtered, "payment_method", "revenue")
    fig6 = go.Figure(go.Bar(
        x=list(payment_data),
        y=list(payment_data.values()),
        marker_color="#5B83B4",
        hovertemplate="%{x}<br>₹%{y:,.2f}<extra></extra>"
    ))
    chart_layout(fig6, "6. Revenue by Payment Method",
                 "Payment Method", "Revenue (₹)")

    # 7. Discount bands
    discount_counts = Counter()
    for r in filtered:
        d = r["discount_num"]
        if d == 0:
            band = "0%"
        elif d <= 10:
            band = "0–10%"
        elif d <= 20:
            band = "10–20%"
        elif d <= 30:
            band = "20–30%"
        elif d <= 50:
            band = "30–50%"
        else:
            band = "Above 50%"
        discount_counts[band] += 1

    discount_order = [
        "0%", "0–10%", "10–20%", "20–30%", "30–50%", "Above 50%"
    ]
    fig7 = go.Figure(go.Bar(
        x=discount_order,
        y=[discount_counts[b] for b in discount_order],
        marker_color="#E39C37",
        hovertemplate="%{x}<br>%{y:,} transactions<extra></extra>"
    ))
    chart_layout(fig7, "7. Transactions by Discount Range",
                 "Discount Range", "Transactions")

    # 8. Refunds by reason
    refund_data = defaultdict(float)
    for r in filtered_returns:
        refund_data[r.get("return_reason", "Unknown")] += number(
            r.get("refund_amount")
        )

    fig8 = go.Figure(go.Bar(
        x=list(refund_data),
        y=list(refund_data.values()),
        marker_color="#249B78",
        hovertemplate="%{x}<br>Refund: ₹%{y:,.2f}<extra></extra>"
    ))
    chart_layout(fig8, "8. Refunds by Return Reason",
                 "Return Reason", "Refund (₹)")

    charts = [fig1, fig2, fig3, fig4, fig5, fig6, fig7, fig8]
    for i in range(0, 8, 2):
        left, right = st.columns(2)
        left.plotly_chart(
            charts[i], use_container_width=True,
            key=f"overview_chart_{i}"
        )
        right.plotly_chart(
            charts[i + 1], use_container_width=True,
            key=f"overview_chart_{i+1}"
        )

    st.divider()
    st.subheader("Quick Business Insights")

    if region_data:
        best_region = max(region_data, key=region_data.get)
        st.write(
            f"**Leading region:** {best_region} "
            f"with {money(region_data[best_region])} revenue."
        )

    if category_data:
        best_category = max(category_data, key=category_data.get)
        st.write(
            f"**Leading category:** {best_category} "
            f"with {money(category_data[best_category])} revenue."
        )

    if product_data:
        best_product = max(product_data, key=product_data.get)
        st.write(
            f"**Top product by revenue:** {best_product} "
            f"with {money(product_data[best_product])} revenue."
        )


# --------------------------------------------------
# SALES EXPLORER PAGE
# --------------------------------------------------
elif page == "Sales Explorer":
    st.subheader("Sales Explorer")
    st.write("Search and inspect the sales records matching your filters.")

    search = st.text_input(
        "Search by order ID, customer, product or sales ID",
        key="search_sales"
    ).strip().lower()

    explorer_rows = filtered
    if search:
        explorer_rows = [
            r for r in filtered
            if search in str(r["order_id"]).lower()
            or search in str(r["sales_id"]).lower()
            or search in r["customer_name"].lower()
            or search in r["product_name"].lower()
        ]

    st.metric("Matching Sales Records", f"{len(explorer_rows):,}")

    display_rows = []
    for r in explorer_rows:
        display_rows.append({
            "Sales ID": r["sales_id"],
            "Order ID": r["order_id"],
            "Date": str(r["date"]),
            "Customer": r["customer_name"],
            "Product": r["product_name"],
            "Category": r["category"],
            "Region": r["region_name"],
            "Quantity": r["quantity_num"],
            "Payment": r["payment_method"],
            "Revenue (₹)": round(r["revenue"], 2),
            "Profit (₹)": round(r["profit"], 2)
        })

    st.dataframe(
        display_rows,
        use_container_width=True,
        hide_index=True,
        height=500
    )

    st.download_button(
        "⬇ Download Explorer Results",
        data=export_csv(explorer_rows),
        file_name="sales_explorer_results.csv",
        mime="text/csv"
    )


# --------------------------------------------------
# RETURNS ANALYSIS PAGE
# --------------------------------------------------
elif page == "Returns Analysis":
    st.subheader("Returns Analysis")
    st.write("Return records linked to the sales selected in the sidebar.")

    return_count = len(filtered_returns)
    returned_units = sum(
        number(r.get("return_quantity")) for r in filtered_returns
    )
    refund_total = sum(
        number(r.get("refund_amount")) for r in filtered_returns
    )

    a, b, c = st.columns(3)
    a.metric("Return Transactions", f"{return_count:,}")
    b.metric("Units Returned", f"{returned_units:,.0f}")
    c.metric("Total Refunds", money(refund_total))

    reason_data = defaultdict(float)
    for r in filtered_returns:
        reason_data[r.get("return_reason", "Unknown")] += number(
            r.get("refund_amount")
        )

    if reason_data:
        fig = go.Figure(go.Bar(
            x=list(reason_data),
            y=list(reason_data.values()),
            marker_color="#2878B5",
            hovertemplate="%{x}<br>Refund: ₹%{y:,.2f}<extra></extra>"
        ))
        chart_layout(fig, "Refund Amount by Return Reason",
                     "Return Reason", "Refund (₹)")
        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("No return records match the current filters.")

    return_display = []
    for r in filtered_returns:
        return_display.append({
            "Return ID": r.get("return_id"),
            "Sales ID": r.get("sales_id"),
            "Return Date": r.get("return_date"),
            "Quantity": r.get("return_quantity"),
            "Reason": r.get("return_reason"),
            "Refund (₹)": number(r.get("refund_amount"))
        })

    st.subheader("Return Records")
    st.dataframe(
        return_display,
        use_container_width=True,
        hide_index=True,
        height=400
    )

    csv_output = io.StringIO()
    if return_display:
        writer = csv.DictWriter(
            csv_output, fieldnames=list(return_display[0].keys())
        )
        writer.writeheader()
        writer.writerows(return_display)

    st.download_button(
        "⬇ Download Returns CSV",
        data=csv_output.getvalue().encode("utf-8-sig"),
        file_name="filtered_returns.csv",
        mime="text/csv"
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.divider()
st.caption(
    "Data source: data/clean/sales.csv joined with customers.csv, "
    "products.csv and regions.csv. Returns analysis uses "
    "data/clean/returns.csv."
)
st.caption(
    "Sales Performance Dashboard | P11 | "
    "Figures are based on the project's cleaned datasets."
)
