# Time Series Preparation

## Project Overview

This project prepares a synthetic demand dataset for time series analysis and forecasting.

The original dataset contains 160 records across three SKUs, with date, SKU, units, and promotion fields.

The goal is to inspect, validate, sort, and prepare the data while preserving the original input and documenting all changes.

## Input Files

- `practice-data.csv`: Original synthetic dataset containing 160 records.
- `data-dictionary.csv`: Describes the dataset fields and their meanings.
- `validation-template.csv`: Records expected results, observed results, test status, and evidence.

## Data Inspection and Preparation

The original dataset was inspected using Pandas.

The following checks and preparation steps were performed:

1. Checked the dataset dimensions and data types.
2. Checked for missing values.
3. Checked for duplicate rows.
4. Converted the `date` column into datetime format.
5. Sorted the records by SKU and date.
6. Reset the row index after sorting.
7. Checked date intervals for each SKU to identify gaps.
8. Checked for duplicate date-SKU combinations.
9. Reviewed the promotion values and units distribution.

### Inspection Results

- Total records: 160
- Number of SKUs: 3
- Missing values: 0
- Complete duplicate rows: 0
- Duplicate date-SKU combinations: 0
- Negative unit values: 0
- Observed date interval: 1 day between consecutive records for each SKU.

No missing values were found. No values were filled or modified to replace missing data.

## Output

The prepared dataset was saved as:

`output/cleaned_timeseries.csv`

The output contains the original four fields:

- `date`
- `sku`
- `units`
- `promotion`

The records are sorted by SKU and date. The original input dataset was preserved without modification.

## Validation

Three validation tests were performed using `validate_timeseries.py`:

1. **Normal input:** Verified that the dataset loads successfully and contains 160 records.
2. **Empty input:** Verified that an empty DataFrame is detected.
3. **Constraint violation:** Created a sample dataset with a duplicate date-SKU combination and verified that the duplicate is detected.

All three tests passed.

These tests verify the individual validation checks using normal and deliberately created test data. They do not constitute a complete automated test of the entire preparation pipeline.

Detailed expected results, observed results, and evidence are recorded in `validation/validation-template.csv`.

## How to Reproduce

1. Ensure Python and Pandas are installed.
2. Place the original CSV files inside the `input` folder.
3. Run the preparation script:

   `python prepare_timeseries.py`

4. The cleaned dataset will be generated in the `output` folder.
5. Run the validation script:

   `python validate_timeseries.py`

The validation results can be reviewed in `validation/validation-template.csv`.

## Assumptions and Limitations

1. Each SKU is expected to have at most one record per date. Duplicate date-SKU combinations are therefore treated as a constraint violation.
2. The data appears to follow a daily time interval, based on the observed one-day differences between consecutive records.
3. The original promotion values (0 and 1) were preserved. Their exact business meaning was not specified in the data dictionary.
4. No missing values were found, so no missing-value replacement was necessary.
5. The dataset contains synthetic practice data and is not intended to represent actual business demand.
