import json
import shutil
from pathlib import Path

from analytics.calculate_kpis import calculate_kpis
from analytics.visualization import generate_charts


def main():
    base_dir = Path(__file__).resolve().parent.parent

    reports_dir = base_dir / "reports"
    reports_charts_dir = reports_dir / "charts"
    analytics_charts_dir = base_dir / "analytics" / "charts"

    reports_dir.mkdir(parents=True, exist_ok=True)
    reports_charts_dir.mkdir(parents=True, exist_ok=True)
    analytics_charts_dir.mkdir(parents=True, exist_ok=True)

    print("\n========== P9 SALES ANALYSIS ==========\n")

    # Step 1: Calculate KPIs and prepare analysis data
    analysis_data = calculate_kpis(base_dir)
    kpis = analysis_data["kpis"]

    # Step 2: Save KPI results
    kpi_file = reports_dir / "kpis.json"

    with kpi_file.open("w", encoding="utf-8") as file:
        json.dump(kpis, file, indent=4)

    print("KPI results saved:", kpi_file)

    # Step 3: Generate all charts
    generate_charts(analysis_data, reports_charts_dir)

    # Step 4: Copy charts to analytics/charts
    for chart_file in reports_charts_dir.glob("*.png"):
        shutil.copy2(chart_file, analytics_charts_dir / chart_file.name)

    print("\n========== KPI RESULTS ==========\n")

    for key, value in kpis.items():
        print(f"{key}: {value}")

    print("\nKPI file:", kpi_file)
    print("Reports charts:", reports_charts_dir)
    print("Analytics charts:", analytics_charts_dir)
    print("\nP9 analysis completed successfully.")


if __name__ == "__main__":
    main()
