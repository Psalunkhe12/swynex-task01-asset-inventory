
import pandas as pd
from pathlib import Path

# Locate the project directory
project_dir = Path(__file__).resolve().parent.parent

# Load the original practice dataset
file_path = project_dir / "input" / "practice-data.csv"

df = pd.read_csv(file_path)

print("\n===== DATASET INSPECTION =====")

# Display dataset dimensions
print("\nTotal records and columns:")
print(df.shape)

# Display column names
print("\nColumn names:")
print(df.columns.tolist())

# Display first five records
print("\nFirst five records:")
print(df.head())

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Identify unique assets
print("\nUnique assets:")
print(df["asset"].unique())

print("\nTotal unique assets:")
print(df["asset"].nunique())

print("\n===== INSPECTION COMPLETED =====")

