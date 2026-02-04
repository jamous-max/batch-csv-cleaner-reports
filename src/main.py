from pathlib import Path
from cleaner import clean_dataframe
from reporter import generate_report, save_report
from file_loader import load_all_csv

# --------------------
# Paths
# --------------------
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"
REPORTS_DIR = BASE_DIR / "reports"

OUTPUT_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)

# --------------------
# Load all CSV files
# --------------------
all_csv_data, load_summary = load_all_csv(INPUT_DIR)

# --------------------
# Process each CSV
# --------------------
for csv_file, df in all_csv_data:
    # Inspect before cleaning
    rows_before = len(df)
    missing_before = df.isna().sum()

    # Clean
    clean_df = clean_dataframe(df)
    rows_after = len(clean_df)
    columns = list(clean_df.columns)

    # Save cleaned CSV
    output_file = OUTPUT_DIR / csv_file.name
    clean_df.to_csv(output_file, index=False)

    # Generate report
    report_text = generate_report(rows_before, rows_after, columns, missing_before)
    report_file = REPORTS_DIR / f"{csv_file.stem}_report.txt"
    save_report(report_text, report_file)

    print(f"✅ Processed {csv_file.name}")

# --------------------
# Final summary
# --------------------
print("\n--- Final Summary ---")
print(f"Total CSV files found: {load_summary['total_files']}")
print(f"Processed files: {load_summary['processed_files']}")
print(f"Skipped files: {load_summary['skipped_files']}")

print("\nAll CSV files processed successfully ✅")
