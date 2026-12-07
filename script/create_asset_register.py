
import pandas as pd
from pathlib import Path

# 1. Locate the project directory
project_dir = Path(__file__).resolve().parent.parent

# 2. Define input and output paths
input_file = project_dir / "input" / "practice-data.csv"
output_file = project_dir / "output" / "asset_register.csv"

# 3. Load original dataset
df = pd.read_csv(input_file)

print("===== ASSET INVENTORY PROCESS =====")

# 4. Check required columns
required_columns = ["event_id", "asset", "service"]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

# 5. Identify missing asset identifiers
if df["asset"].isna().any():
    raise ValueError(
        "Missing asset identifiers found. "
        "Cannot create a complete register."
    )

# 6. Create one record per unique asset
asset_register = (
    df.groupby("asset", sort=True)
    .agg(
        services_observed=(
            "service",
            lambda x: "; ".join(sorted(x.dropna().unique()))
        ),
        source_event_count=("event_id", "nunique"),
        source_event_ids=(
            "event_id",
            lambda x: "; ".join(sorted(x.unique()))
        )
    )
    .reset_index()
)

# 7. Rename asset column
asset_register.rename(
    columns={"asset": "asset_id"},
    inplace=True
)

# 8. Record ownership limitation
# The original dataset does not provide owner information.
asset_register["owner"] = "Not provided in source"

# 9. Add source ownership status
asset_register["owner_status"] = "Not supplied"

# 10. Create output directory if needed
output_file.parent.mkdir(parents=True, exist_ok=True)

# 11. Export asset register
asset_register.to_csv(output_file, index=False)

# 12. Display results
print("\nAsset Register:")
print(asset_register.to_string(index=False))

print("\nTotal unique assets:", len(asset_register))
print("Total source records:", len(df))

print("\nOutput saved successfully:")
print(output_file)

print("\n===== PROCESS COMPLETED =====")

