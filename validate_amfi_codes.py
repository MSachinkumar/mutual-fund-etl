
import pandas as pd
from pathlib import Path

# File paths
fund_file = Path("data/raw/01_fund_master.csv")
nav_file = Path("data/raw/02_nav_history.csv")
report_file = Path("reports/data_quality_summary.txt")

# Load datasets
fund_df = pd.read_csv(fund_file)
nav_df = pd.read_csv(nav_file)

# Extract unique AMFI codes
fund_codes = set(fund_df["amfi_code"].dropna().astype(int))
nav_codes = set(nav_df["amfi_code"].dropna().astype(int))

# Compare codes
matching_codes = fund_codes.intersection(nav_codes)
missing_codes = fund_codes.difference(nav_codes)

# Calculate validation percentage
total_codes = len(fund_codes)
matched_count = len(matching_codes)

validation_percentage = (
    matched_count / total_codes * 100 if total_codes else 0
)

# Additional data quality checks
missing_values = nav_df.isnull().sum().sum()
duplicate_records = nav_df.duplicated().sum()

# Generate report
report = f"""
MUTUAL FUND DATA QUALITY SUMMARY
================================

FUND MASTER
-----------
Total records: {len(fund_df)}
Unique AMFI codes: {total_codes}

NAV HISTORY
-----------
Total records: {len(nav_df)}
Unique AMFI codes: {len(nav_codes)}

AMFI CODE VALIDATION
--------------------
Matching codes: {matched_count}
Missing codes: {len(missing_codes)}
Validation percentage: {validation_percentage:.2f}%

Missing AMFI Codes:
{sorted(missing_codes)}

DATA QUALITY CHECKS
-------------------
Missing values in NAV history: {missing_values}
Duplicate NAV records: {duplicate_records}

VALIDATION STATUS:
{"PASS" if not missing_codes else "REVIEW REQUIRED"}
"""

# Display report
print(report)

# Save report
report_file.parent.mkdir(parents=True, exist_ok=True)
report_file.write_text(report)

print(f"Report saved to: {report_file}")
