import csv
from pathlib import Path
from openpyxl import Workbook, load_workbook


def write_sample_excel(path: Path) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Volunteers"
    ws.append(["volunteer", "city", "hours"])
    rows = [
        ["صالح", "حائل", 6.0],
        ["سارة", "الرياض", 4.5],
        ["أحمد", "حائل", 5.5],
        ["نورة", "جدة", 8.0],
    ]
    for r in rows:
        ws.append(r)
    wb.save(path)


def excel_to_csv(excel_path: Path, csv_path: Path) -> None:
    wb = load_workbook(excel_path, data_only=True)
    ws = wb.active
    with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        for row in ws.iter_rows(values_only=True):
            writer.writerow(row)


if __name__ == "__main__":
    xlsx_file = Path("volunteers_sample.xlsx")
    csv_file = Path("volunteers_sample.csv")
    write_sample_excel(xlsx_file)
    excel_to_csv(xlsx_file, csv_file)
    print("تم إنشاء volunteers_sample.xlsx و volunteers_sample.csv")
