from pathlib import Path
import pandas as pd


def analyze(csv_path: Path) -> None:
    df = pd.read_csv(csv_path)
    print("عدد السجلات:", len(df))
    print("إجمالي الساعات:", df["hours"].sum())
    print("\nملخص حسب المدينة:")
    summary = df.groupby("city")["hours"].agg(["count", "sum", "mean"])
    print(summary)


if __name__ == "__main__":
    analyze(Path("volunteers_sample.csv"))
