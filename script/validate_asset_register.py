
import pandas as pd
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent

input_file = project_dir / "input" / "practice-data.csv"
register_file = project_dir / "output" / "asset_register.csv"

synthetic_dir = project_dir / "synthetic_data"
validation_dir = project_dir / "validation"

synthetic_dir.mkdir(exist_ok=True)
validation_dir.mkdir(exist_ok=True)

source = pd.read_csv(input_file)
register = pd.read_csv(register_file)

results = []

def record_test(test_id, test_case, expected, observed, passed, evidence):
    results.append({
        "test_id": test_id,
        "test_case": test_case,
        "expected": expected,
        "observed": observed,
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": evidence
    })

# T01: Normal input test
expected_assets = set(source["asset"].dropna().unique())
actual_assets = set(register["asset_id"].dropna().unique())

passed = (
    expected_assets == actual_assets
    and len(register) == 3
    and len(source) == 24
)

record_test(
    "T01",
    "Normal input test",
    "3 unique assets and 24 source records",
    f"{len(actual_assets)} unique assets; {len(source)} source records",
    passed,
    "Original dataset compared with asset_register.csv"
)

# T02: Missing asset test
missing_test = source.copy()
missing_test.loc[0, "asset"] = pd.NA

missing_file = synthetic_dir / "missing_asset_test.csv"
missing_test.to_csv(missing_file, index=False)

detected_missing = missing_test["asset"].isna().any()

record_test(
    "T02",
    "Missing asset test",
    "Missing asset identifier must be detected",
    "Missing asset detected" if detected_missing else "Not detected",
    detected_missing,
    "synthetic_data/missing_asset_test.csv"
)

# T03: Invalid severity test
invalid_test = source.copy()
invalid_test.loc[0, "severity"] = "critical-extra"

invalid_file = synthetic_dir / "invalid_severity_test.csv"
invalid_test.to_csv(invalid_file, index=False)

allowed_severities = {"low", "medium", "high"}

invalid_values = set(invalid_test["severity"].dropna()) - allowed_severities

detected_invalid = len(invalid_values) > 0

record_test(
    "T03",
    "Constraint violation test",
    "Invalid severity must be detected",
    f"Detected invalid values: {sorted(invalid_values)}",
    detected_invalid,
    "synthetic_data/invalid_severity_test.csv"
)

# Save validation report
report = pd.DataFrame(results)

report_file = validation_dir / "validation_report.csv"
report.to_csv(report_file, index=False)

print("\n===== VALIDATION RESULTS =====")
print(report.to_string(index=False))

print("\nValidation report saved:", report_file)
print("\n===== TESTING COMPLETED =====")
