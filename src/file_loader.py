from pathlib import Path
from loader import load_csv

# --------------------
# Load all CSV files from input directory
# --------------------
def load_all_csv(input_dir: Path):
    """
    Load all CSV files in a folder.
    Skips empty or invalid CSV files.
    Returns:
      - list of tuples: (file_path, DataFrame)
      - summary dict
    """

    # Find all CSV files
    csv_files = list(input_dir.glob("*.csv"))

    all_data = []
    skipped = 0

    # Load each CSV file safely
    for csv_file in csv_files:
        try:
            df = load_csv(csv_file)

            # Skip empty CSV files
            if df.empty:
                print(f" Skipped empty file: {csv_file.name}")
                skipped += 1
                continue

            all_data.append((csv_file, df))

        except Exception as e:
            print(f" Failed to load {csv_file.name}: {e}")
            skipped += 1

    summary = {
        "total_files": len(csv_files),
        "processed_files": len(all_data),
        "skipped_files": skipped
    }

    return all_data, summary
