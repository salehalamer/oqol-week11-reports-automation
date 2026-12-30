from datetime import datetime
from pathlib import Path
import pandas as pd


def generate_monthly_report(input_path: Path, output_path: Path) -> None:
    if input_path.suffix.lower() == ".csv":
        df = pd.read_csv(input_path)
    else:
        df = pd.read_excel(input_path)

    total_records = len(df)
    total_hours = float(df["hours"].sum())

    by_city = (
        df.groupby("city", dropna=False)["hours"]
        .agg(records="count", hours="sum")
        .reset_index()
    )

    lines = [
        "# التقرير الشهري التلقائي لساعات التطوع",
        f"- تاريخ التوليد: {datetime.now().strftime('%Y-%m-%d')}",
        f"- إجمالي السجلات: {total_records}",
        f"- إجمالي الساعات: {total_hours:.2f}",
        "",
        "## التوزيع حسب المدينة",
    ]
    for _, row in by_city.iterrows():
        lines.append(
            f"- {row['city']}: {int(row['records'])} سجل | {float(row['hours']):.2f} ساعة"
        )

    output_path.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    src = Path("volunteers_sample.xlsx")
    if not src.exists():
        from excel_csv_io import write_sample_excel
        write_sample_excel(src)
    generate_monthly_report(src, Path("monthly_report.md"))
    print("تم توليد monthly_report.md")
