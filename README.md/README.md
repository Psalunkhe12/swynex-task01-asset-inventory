# TASK 01 – Inventory Lab Assets

## 1. Project Overview

This project was completed as part of the Security Analyst Internship at Swynex.

The objective is to inventory fictional lab assets using the supplied practice dataset and generate a structured Asset Register.

The project uses Python and Pandas to process event records, identify unique assets, summarize associated services and maintain references to the original records.

## 2. Tools and Technologies

- Operating System: Windows 11
- Programming Language: Python 3.12
- Code Editor: Visual Studio Code
- Library: Pandas
- Input Format: CSV
- Output Format: CSV

## 3. Input Files

The following supplied files were used:

- practice-data.csv – Original practice dataset.
- data-dictionary.csv – Field descriptions and meanings.
- validation-template.csv – Validation test template.

The original input files were preserved without modification.

## 4. Methodology

The project was completed using the following workflow:

1. Inspected the original dataset.
2. Identified the dataset columns and their meanings.
3. Checked the number of records and missing values.
4. Identified unique asset identifiers.
5. Grouped event records by asset.
6. Summarized associated services and source event IDs.
7. Generated the Asset Register as a CSV file.
8. Performed three validation checks.

## 5. Asset Inventory Results

The original dataset contained 24 event records and 3 unique asset identifiers.

The identified assets were:

- LAB-01
- LAB-02
- LAB-03

The generated Asset Register contains one entry per unique asset.

## 6. Validation

Three validation cases were performed:

| Test ID | Description | Result |
|---|---|---|
| T01 | Normal input test | PASS |
| T02 | Missing asset test | PASS |
| T03 | Invalid severity test | PASS |

Synthetic examples were used for the missing asset and invalid severity tests.

The results were saved in validation/validation_report.csv.

## 7. Assumptions and Limitations

- All records represent fictional practice data.
- Only assets supplied in the original dataset were inventoried.
- Asset ownership information was not available in the supplied input.
- Therefore, owners are marked as "Not provided in source".
- Hostnames, IP addresses, operating systems and physical locations were not supplied.
- Synthetic records were used only for validation purposes.
- No real accounts, production systems or external infrastructure were accessed.

## 8. Project Structure

```text
TASK_01_ASSET_INVENTORY/
│
├── input/
├── output/
├── script/
├── validation/
├── synthetic_data/
├── evidence/
└── README.md
```

## 9. How to Execute

Install the required library:

```bash
python -m pip install pandas
```

Run the dataset inspection:

```bash
python script/inspect_data.py
```

Generate the Asset Register:

```bash
python script/create_asset_register.py
```

Run the validation tests:

```bash
python script/validate_asset_register.py
```

## 10. Conclusion

The project successfully generated a structured Asset Register containing three unique fictional lab assets from 24 supplied event records.

Three validation cases were executed successfully.

The resulting inventory preserves source traceability and clearly identifies unavailable ownership information.

This project demonstrates basic asset inventory, CSV processing, data validation and technical documentation skills.