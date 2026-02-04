from pathlib import Path

def generate_report(rows_before, rows_after, columns, missing_before):
    report = []
    report.append("--- Cleaning Report ---")
    report.append(f"Rows before cleaning: {rows_before}")
    report.append(f"Rows after cleaning: {rows_after}")
    report.append(f"Number of columns: {len(columns)}")
    report.append(f"Columns: {columns}")
    report.append("")
    report.append("Missing values before cleaning:")
    report.append(str(missing_before))

    return "\n".join(report)


def save_report(report_text, report_path: Path):
    report_path.parent.mkdir(exist_ok=True)
    report_path.write_text(report_text, encoding="utf-8")
