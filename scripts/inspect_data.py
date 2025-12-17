from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "Level_1.xlsx"
OUTPUT_FILE = ROOT / "outputs" / "inspect_summary.txt"


def main() -> None:
    df = pd.read_excel(DATA_FILE)
    lines = []
    lines.append(df.head().to_string())
    lines.append(f"\nShape: {df.shape}")
    lines.append(f"\nColumns: {list(df.columns)}")
    lines.append("\nSummary:\n" + df.describe(include="all").to_string())
    OUTPUT_FILE.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote summary to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
