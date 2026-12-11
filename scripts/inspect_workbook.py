"""Inspect the EPA Excel workbook before configuring column mappings."""
from pathlib import Path
import pandas as pd

WORKBOOK = Path("data/raw/Tuccillo_et_al_2023_dataset.xlsx")

def main():
    if not WORKBOOK.exists():
        raise FileNotFoundError(
            f"Workbook not found: {WORKBOOK}\n"
            "Download it from https://catalog.data.gov/dataset/tuccillo-et-al-2023-dataset "
            "and save it in data/raw/."
        )

    excel = pd.ExcelFile(WORKBOOK)
    print("\nWORKSHEETS")
    for sheet in excel.sheet_names:
        print(f"\n--- {sheet} ---")
        frame = pd.read_excel(WORKBOOK, sheet_name=sheet, nrows=8)
        print("Columns:")
        for column in frame.columns:
            print(f"  - {column!r}")
        print("\nFirst rows:")
        print(frame.head(5).to_string(index=False))

if __name__ == "__main__":
    main()
