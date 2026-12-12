import pandas as pd
import numpy as np
print("Our Data Cleaning Project")
print("========================")

print("Pandas version:", pd.__version__)

from pathlib import Path

# Locate our project folder
project_folder = Path(__file__).resolve().parent.parent

# Locate the Excel dataset
excel_file = project_folder / "Volve production data.xlsx"

# Open the Excel workbook
workbook = pd.ExcelFile(excel_file)

# Display the sheet names
print("\nSheets available in the Excel file:")
print(workbook.sheet_names)
# Load the daily production worksheet
df = pd.read_excel(excel_file, sheet_name="Daily Production Data")

# Display dataset information
print("\nDataset successfully loaded!")
print("Number of rows and columns:", df.shape)

# Display the first 5 rows
print("\nFirst 5 records:")
print(df.head())
# Display all column names
print("\nAll column names:")

for number, column in enumerate(df.columns, start=1):
    print(f"{number}. {column}")
    # Check the data types of each column
print("\nDATA TYPES")
print(df.dtypes)

# Check for missing values
print("\nMISSING VALUES")
missing_summary = pd.DataFrame({
    "Missing Values": df.isna().sum(),
    "Missing Percentage": (df.isna().mean() * 100).round(2)
})

print(missing_summary.sort_values(by="Missing Values", ascending=False))

# Investigate missing production data

production_columns = [
    "BORE_OIL_VOL",
    "BORE_GAS_VOL",
    "BORE_WAT_VOL"
]

# Count records where all three production volumes are missing
all_production_missing = df[production_columns].isna().all(axis=1)

print("\nPRODUCTION DATA INVESTIGATION")
print("Records where all three production volumes are missing:",
      all_production_missing.sum())

print("Records where at least one production volume is missing:",
      df[production_columns].isna().any(axis=1).sum())

print("\nFLOW KIND COUNTS")
print(df["FLOW_KIND"].value_counts())

print("\nWELL TYPE COUNTS")
print(df["WELL_TYPE"].value_counts())

# Investigate missing production volumes by flow category
print("\nMISSING PRODUCTION VALUES BY FLOW KIND")

for flow_kind, group in df.groupby("FLOW_KIND"):
    print(f"\nFlow kind: {flow_kind}")
    print("Number of records:", len(group))
    print("Oil volume missing:", group["BORE_OIL_VOL"].isna().sum())
    print("Gas volume missing:", group["BORE_GAS_VOL"].isna().sum())
    print("Water volume missing:", group["BORE_WAT_VOL"].isna().sum())

    # Investigate water injection volume

print("\nWATER INJECTION VOLUME BY FLOW KIND")

for flow_kind, group in df.groupby("FLOW_KIND"):

    total_records = len(group)
    missing_values = group["BORE_WI_VOL"].isna().sum()
    available_values = group["BORE_WI_VOL"].notna().sum()

    print(f"\nFlow kind: {flow_kind}")
    print("Total records:", total_records)
    print("Missing water injection volume:", missing_values)
    print("Available water injection volume:", available_values)

    # Investigate water injection values in production records

unusual_records = df[
    (df["FLOW_KIND"] == "production") &
    (df["BORE_WI_VOL"].notna())
]

print("\nPRODUCTION RECORDS WITH WATER INJECTION VALUES")
print(unusual_records[
    ["DATEPRD", "WELL_BORE_CODE", "FLOW_KIND", "BORE_WI_VOL"]
])

# Examine injection volumes for injection records
injection_data = df[df["FLOW_KIND"] == "injection"]

print("\nINJECTION VOLUME STATISTICS")
print(injection_data["BORE_WI_VOL"].describe())

print("\nNumber of zero injection volumes:")
print((injection_data["BORE_WI_VOL"] == 0).sum())

# Investigate duplicate records

print("\nDUPLICATE RECORD INVESTIGATION")

# Check for exact duplicate rows
exact_duplicates = df.duplicated().sum()

print("Exact duplicate rows:", exact_duplicates)

# Check for repeated date and well combinations
potential_duplicates = df.duplicated(
    subset=["DATEPRD", "WELL_BORE_CODE"],
    keep=False
)

print("Records with repeated date and well combinations:",
      potential_duplicates.sum())

# Display potential duplicates for investigation
if potential_duplicates.sum() > 0:
    print("\nPotential duplicate records:")
    print(df.loc[
        potential_duplicates,
        ["DATEPRD", "WELL_BORE_CODE", "FLOW_KIND",
         "BORE_OIL_VOL", "BORE_GAS_VOL", "BORE_WAT_VOL"]
    ].head(20))

    # DATA RANGE AND VALUE INVESTIGATION

print("\n--- DATASET DATE RANGE ---")
print("Earliest date:", df["DATEPRD"].min())
print("Latest date:", df["DATEPRD"].max())

print("\n--- WELL INFORMATION ---")
print("Number of unique wells:", df["WELL_BORE_CODE"].nunique())
print("\nRecords per well:")
print(df["WELL_BORE_CODE"].value_counts())

print("\n--- NUMERICAL DATA SUMMARY ---")
print(df.describe())

print("\n--- NEGATIVE PRODUCTION VALUES ---")

production_columns = [
    "BORE_OIL_VOL",
    "BORE_GAS_VOL",
    "BORE_WAT_VOL",
    "BORE_WI_VOL"
]

for column in production_columns:
    negative_count = (df[column] < 0).sum()
    print(f"{column}: {negative_count} negative values")

print("\n--- OPERATING HOURS INVESTIGATION ---")
print("Minimum operating hours:", df["ON_STREAM_HRS"].min())
print("Maximum operating hours:", df["ON_STREAM_HRS"].max())
print("Records with operating hours greater than 24:",
      (df["ON_STREAM_HRS"] > 24).sum())

      # INVESTIGATE SUSPICIOUS VALUES

# 1. Negative water production records
print("\n--- NEGATIVE WATER PRODUCTION RECORDS ---")

negative_water = df[df["BORE_WAT_VOL"] < 0]

print(negative_water[
    ["DATEPRD", "WELL_BORE_CODE", "FLOW_KIND",
     "ON_STREAM_HRS", "BORE_OIL_VOL",
     "BORE_GAS_VOL", "BORE_WAT_VOL"]
])


# 2. Operating hours above 24
print("\n--- RECORDS WITH OPERATING HOURS ABOVE 24 ---")

high_hours = df[df["ON_STREAM_HRS"] > 24]

print(high_hours[
    ["DATEPRD", "WELL_BORE_CODE", "FLOW_KIND",
     "ON_STREAM_HRS", "BORE_OIL_VOL",
     "BORE_GAS_VOL", "BORE_WAT_VOL", "BORE_WI_VOL"]
])


# 3. Check operating hours equal to zero
print("\n--- RECORDS WITH ZERO OPERATING HOURS ---")

zero_hours = df[df["ON_STREAM_HRS"] == 0]

print("Number of records with zero hours:", len(zero_hours))

print(zero_hours[
    ["DATEPRD", "WELL_BORE_CODE", "FLOW_KIND",
     "ON_STREAM_HRS", "BORE_OIL_VOL",
     "BORE_GAS_VOL", "BORE_WAT_VOL", "BORE_WI_VOL"]
].head(10))

# FURTHER DATA QUALITY INVESTIGATION

# 1. Zero operating hours but positive production
print("\n--- ZERO HOURS WITH POSITIVE PRODUCTION ---")

zero_hours_positive_production = df[
    (df["ON_STREAM_HRS"] == 0) &
    (
        (df["BORE_OIL_VOL"] > 0) |
        (df["BORE_GAS_VOL"] > 0) |
        (df["BORE_WAT_VOL"] > 0)
    )
]

print("Number of records:", len(zero_hours_positive_production))

print(zero_hours_positive_production[
    ["DATEPRD", "WELL_BORE_CODE", "FLOW_KIND",
     "ON_STREAM_HRS", "BORE_OIL_VOL",
     "BORE_GAS_VOL", "BORE_WAT_VOL"]
])


# 2. Examine operating hours above 24
print("\n--- EXACT OPERATING HOURS ABOVE 24 ---")

print(high_hours[
    ["DATEPRD", "WELL_BORE_CODE",
     "ON_STREAM_HRS"]
].to_string(index=False))


# 3. Examine the negative water values in context
print("\n--- NEGATIVE WATER RECORDS WITH CONTEXT ---")

for index in negative_water.index:

    print("\nRecord index:", index)

    print(df.loc[index - 2:index + 2, [
        "DATEPRD",
        "WELL_BORE_CODE",
        "ON_STREAM_HRS",
        "BORE_OIL_VOL",
        "BORE_GAS_VOL",
        "BORE_WAT_VOL"
    ]])

    # INVESTIGATE THE PATTERN OF OPERATING HOURS ABOVE 24

print("\n--- INVESTIGATING DATES WITH OPERATING HOURS ABOVE 24 ---")

# Extract records where operating hours exceed 24
high_hours = df[df["ON_STREAM_HRS"] > 24].copy()

# Extract the calendar date
high_hours["DAY"] = high_hours["DATEPRD"].dt.day
high_hours["MONTH"] = high_hours["DATEPRD"].dt.month
high_hours["YEAR"] = high_hours["DATEPRD"].dt.year

# Show the dates and number of affected wells
print("\nNumber of affected records per date:")

print(
    high_hours.groupby("DATEPRD")["WELL_BORE_CODE"]
    .count()
    .sort_values(ascending=False)
)

# Check the operating hours values
print("\nOperating hours values:")

print(
    high_hours["ON_STREAM_HRS"]
    .value_counts()
    .sort_index()
)

# Check which wells are affected
print("\nAffected wells:")

print(
    high_hours["WELL_BORE_CODE"]
    .value_counts()
)

# Check whether all records occur in October
print("\nMonths in which these records occur:")

print(
    high_hours["MONTH"]
    .value_counts()
    .sort_index()
)

# INVESTIGATE FLOW KIND AND WELL TYPE CONSISTENCY

print("\n--- FLOW KIND VS WELL TYPE ---")

# Compare the two columns
comparison = pd.crosstab(df["FLOW_KIND"], df["WELL_TYPE"])

print("\nCross-tabulation:")
print(comparison)


# Identify records that do not match the expected classification
mismatch = df[
    (
        (df["FLOW_KIND"] == "production") &
        (df["WELL_TYPE"] != "OP")
    )
    |
    (
        (df["FLOW_KIND"] == "injection") &
        (df["WELL_TYPE"] != "WI")
    )
]

print("\nNumber of mismatched records:", len(mismatch))

print("\nMismatched records:")
print(
    mismatch[
        ["DATEPRD", "WELL_BORE_CODE", "FLOW_KIND", "WELL_TYPE"]
    ]
)

# INVESTIGATE THE 18 CLASSIFICATION MISMATCHES

print("\n--- MISMATCHES BY WELL ---")

print(
    mismatch.groupby("WELL_BORE_CODE")
    .size()
)


print("\n--- MISMATCHES BY WELL AND YEAR ---")

mismatch["YEAR"] = mismatch["DATEPRD"].dt.year

print(
    mismatch.groupby(["WELL_BORE_CODE", "YEAR"])
    .size()
)


print("\n--- FULL DETAILS OF MISMATCHED RECORDS ---")

print(
    mismatch[
        [
            "DATEPRD",
            "WELL_BORE_CODE",
            "FLOW_KIND",
            "WELL_TYPE",
            "ON_STREAM_HRS",
            "BORE_OIL_VOL",
            "BORE_GAS_VOL",
            "BORE_WAT_VOL",
            "BORE_WI_VOL"
        ]
    ].to_string(index=False)
)

# ==========================================
# AUTOMATED DATA VALIDATION
# RULE 1: NEGATIVE PRODUCTION VOLUMES
# ==========================================

print("\n" + "=" * 50)
print("RULE 1: NEGATIVE PRODUCTION VOLUME CHECK")
print("=" * 50)


# 1. Define the columns we want to check

production_columns = [
    "BORE_OIL_VOL",
    "BORE_GAS_VOL",
    "BORE_WAT_VOL"
]


# 2. Count negative values in each column

negative_counts = (df[production_columns] < 0).sum()

print("\nNegative values by column:")

print(negative_counts)


# 3. Identify records containing any negative production value

negative_production_mask = (
    df[production_columns] < 0
).any(axis=1)


# 4. Collect suspicious records into a separate table

negative_records = df.loc[
    negative_production_mask
].copy()


# 5. Display the number of suspicious records

print("\nTotal records flagged:")

print(len(negative_records))


# 6. Display the flagged records

print("\nRecords requiring investigation:")

print(
    negative_records[
        [
            "DATEPRD",
            "WELL_BORE_CODE",
            "BORE_OIL_VOL",
            "BORE_GAS_VOL",
            "BORE_WAT_VOL"
        ]
    ].to_string(index=True)
)

production_columns = [
    "BORE_OIL_VOL",
    "BORE_GAS_VOL",
    "BORE_WAT_VOL"
]

# ==========================================
# RULE 2: NEGATIVE WATER INJECTION CHECK
# ==========================================

print("\n" + "=" * 50)
print("RULE 2: NEGATIVE WATER INJECTION CHECK")
print("=" * 50)


# Check for negative injection volumes

negative_injection_mask = df["BORE_WI_VOL"] < 0


# Count negative values

negative_injection_count = negative_injection_mask.sum()

print("\nNegative injection volumes:")

print(negative_injection_count)


# Collect flagged records

negative_injection_records = df.loc[
    negative_injection_mask
].copy()


# Display flagged records

print("\nRecords requiring investigation:")

if len(negative_injection_records) > 0:

    print(
        negative_injection_records[
            [
                "DATEPRD",
                "WELL_BORE_CODE",
                "FLOW_KIND",
                "BORE_WI_VOL"
            ]
        ].to_string(index=True)
    )

else:

    print("No negative injection volumes detected.")

    # ==========================================
# RULE 3: MISSING WATER INJECTION VOLUMES
# ==========================================

print("\n" + "=" * 50)
print("RULE 3: MISSING WATER INJECTION VOLUMES")
print("=" * 50)

# Identify injection records with missing injection volume
missing_injection_mask = (
    (df["FLOW_KIND"] == "injection") &
    (df["BORE_WI_VOL"].isna())
)

# Count flagged records
missing_injection_count = missing_injection_mask.sum()

print("\nInjection records with missing volumes:")
print(missing_injection_count)

# Extract flagged records
missing_injection_records = df.loc[
    missing_injection_mask
].copy()

# Display records requiring investigation
print("\nRecords requiring investigation:")

if len(missing_injection_records) > 0:

    print(
        missing_injection_records[
            [
                "DATEPRD",
                "WELL_BORE_CODE",
                "FLOW_KIND",
                "ON_STREAM_HRS",
                "BORE_WI_VOL"
            ]
        ].head(10).to_string(index=True)
    )

    print("\nShowing first 10 flagged records.")
    print("Total flagged records:", len(missing_injection_records))

else:

    print("No missing injection volumes detected.")

    # ==========================================
# RULE 4: FLOW KIND VS WELL TYPE CHECK
# ==========================================

print("\n" + "=" * 50)
print("RULE 4: FLOW KIND VS WELL TYPE CHECK")
print("=" * 50)

# Identify records where flow kind and well type disagree
mismatch_mask = (
    ((df["FLOW_KIND"] == "production") & (df["WELL_TYPE"] == "WI")) |
    ((df["FLOW_KIND"] == "injection") & (df["WELL_TYPE"] == "OP"))
)

# Count mismatched records
mismatch_count = mismatch_mask.sum()

print("\nNumber of mismatched records:")
print(mismatch_count)

# Extract records for investigation
mismatched_records = df.loc[mismatch_mask].copy()

print("\nRecords requiring investigation:")

if len(mismatched_records) > 0:

    print(
        mismatched_records[
            [
                "DATEPRD",
                "WELL_BORE_CODE",
                "FLOW_KIND",
                "WELL_TYPE",
                "ON_STREAM_HRS",
                "BORE_OIL_VOL",
                "BORE_GAS_VOL",
                "BORE_WAT_VOL",
                "BORE_WI_VOL"
            ]
        ].head(10).to_string(index=False)
    )

    print("\nShowing first 10 mismatched records.")
    print("Total flagged records:", len(mismatched_records))

else:

    print("No mismatched records detected.")

    # ==========================================
# RULE 5: MISSING OPERATING HOURS
# ==========================================

print("\n" + "=" * 50)
print("RULE 5: MISSING OPERATING HOURS")
print("=" * 50)

# Identify records with missing operating hours
missing_hours_mask = df["ON_STREAM_HRS"].isna()

# Count flagged records
missing_hours_count = missing_hours_mask.sum()

print("\nRecords with missing operating hours:")
print(missing_hours_count)

# Extract flagged records
missing_hours_records = df.loc[
    missing_hours_mask
].copy()

print("\nRecords requiring investigation:")

if len(missing_hours_records) > 0:

    print(
        missing_hours_records[
            [
                "DATEPRD",
                "WELL_BORE_CODE",
                "FLOW_KIND",
                "ON_STREAM_HRS",
                "BORE_OIL_VOL",
                "BORE_GAS_VOL",
                "BORE_WAT_VOL",
                "BORE_WI_VOL"
            ]
        ].head(10).to_string(index=False)
    )

    print("\nShowing first 10 flagged records.")
    print("Total flagged records:", len(missing_hours_records))

else:

    print("No missing operating hours detected.")

    # ==========================================
# RULE 6: OPERATING HOURS ABOVE 24
# ==========================================

print("\n" + "=" * 50)
print("RULE 6: OPERATING HOURS ABOVE 24")
print("=" * 50)

# Identify records with operating hours above 24
hours_above_24_mask = df["ON_STREAM_HRS"] > 24

# Count flagged records
hours_above_24_count = hours_above_24_mask.sum()

print("\nRecords with operating hours above 24:")
print(hours_above_24_count)

# Extract flagged records
hours_above_24_records = df.loc[
    hours_above_24_mask
].copy()

print("\nRecords requiring investigation:")

if len(hours_above_24_records) > 0:

    print(
        hours_above_24_records[
            [
                "DATEPRD",
                "WELL_BORE_CODE",
                "FLOW_KIND",
                "ON_STREAM_HRS",
                "BORE_OIL_VOL",
                "BORE_GAS_VOL",
                "BORE_WAT_VOL",
                "BORE_WI_VOL"
            ]
        ].to_string(index=False)
    )

    print("\nTotal flagged records:", len(hours_above_24_records))

else:

    print("No records above 24 operating hours detected.")

    # ==========================================
# RULE 7: ZERO HOURS WITH POSITIVE PRODUCTION
# ==========================================

print("\n" + "=" * 50)
print("RULE 7: ZERO HOURS WITH POSITIVE PRODUCTION")
print("=" * 50)

# Identify records with zero operating hours
zero_hours_mask = df["ON_STREAM_HRS"] == 0

# Identify records with positive production in any volume
positive_production_mask = (
    (df["BORE_OIL_VOL"] > 0) |
    (df["BORE_GAS_VOL"] > 0) |
    (df["BORE_WAT_VOL"] > 0)
)

# Combine both conditions
flagged_mask = zero_hours_mask & positive_production_mask

# Count flagged records
flagged_count = flagged_mask.sum()

print("\nRecords with zero hours but positive production:")
print(flagged_count)

# Extract flagged records
flagged_records = df.loc[flagged_mask].copy()

print("\nRecords requiring investigation:")

if len(flagged_records) > 0:

    print(
        flagged_records[
            [
                "DATEPRD",
                "WELL_BORE_CODE",
                "FLOW_KIND",
                "ON_STREAM_HRS",
                "BORE_OIL_VOL",
                "BORE_GAS_VOL",
                "BORE_WAT_VOL"
            ]
        ].to_string(index=False)
    )

    print("\nTotal flagged records:", len(flagged_records))

else:

    print("No records detected.")

    # ==========================================
# RULE 8: MISSING PRODUCTION VOLUMES
# ==========================================

print("\n" + "=" * 50)
print("RULE 8: MISSING PRODUCTION VOLUMES")
print("=" * 50)

# Identify production records
production_mask = df["FLOW_KIND"] == "production"

# Check for missing values in production volume columns
missing_production_mask = (
    df["BORE_OIL_VOL"].isna() |
    df["BORE_GAS_VOL"].isna() |
    df["BORE_WAT_VOL"].isna()
)

# Combine both conditions
flagged_mask = production_mask & missing_production_mask

# Count flagged records
flagged_count = flagged_mask.sum()

print("\nProduction records with missing volumes:")
print(flagged_count)

# Extract flagged records
flagged_records = df.loc[flagged_mask].copy()

print("\nRecords requiring investigation:")

if len(flagged_records) > 0:

    print(
        flagged_records[
            [
                "DATEPRD",
                "WELL_BORE_CODE",
                "FLOW_KIND",
                "BORE_OIL_VOL",
                "BORE_GAS_VOL",
                "BORE_WAT_VOL"
            ]
        ].to_string(index=False)
    )

    print("\nTotal flagged records:", len(flagged_records))

else:

    print("No missing production volumes detected.")

    print(
        "\nValidation passed: "
        "All production records contain oil, gas, and water volume values."
    )

    # ==========================================
# RULE 9: UNEXPECTED WATER INJECTION DURING PRODUCTION
# ==========================================

print("\n" + "=" * 50)
print("RULE 9: UNEXPECTED WATER INJECTION DURING PRODUCTION")
print("=" * 50)

# Identify production records
production_mask = df["FLOW_KIND"] == "production"

# Identify positive water injection volumes
positive_injection_mask = df["BORE_WI_VOL"] > 0

# Combine both conditions
flagged_mask = production_mask & positive_injection_mask

# Count flagged records
flagged_count = flagged_mask.sum()

print("\nProduction records with positive injection volumes:")
print(flagged_count)

# Extract flagged records
flagged_records = df.loc[flagged_mask].copy()

print("\nRecords requiring investigation:")

if len(flagged_records) > 0:

    print(
        flagged_records[
            [
                "DATEPRD",
                "WELL_BORE_CODE",
                "FLOW_KIND",
                "ON_STREAM_HRS",
                "BORE_OIL_VOL",
                "BORE_GAS_VOL",
                "BORE_WAT_VOL",
                "BORE_WI_VOL"
            ]
        ].to_string(index=False)
    )

    print("\nTotal flagged records:", len(flagged_records))

else:

    print("No positive injection volumes found in production records.")

    print(
        "\nValidation passed: "
        "Production records contain no positive water injection volumes."
    )

    # ==========================================
# RULE 10: UNEXPECTED CATEGORICAL VALUES
# ==========================================

print("\n" + "=" * 50)
print("RULE 10: UNEXPECTED CATEGORICAL VALUES")
print("=" * 50)

# Define expected categories
expected_flow_kind = {"production", "injection"}
expected_well_type = {"OP", "WI"}

# Check FLOW_KIND
actual_flow_kind = set(df["FLOW_KIND"].dropna().unique())

unexpected_flow_kind = actual_flow_kind - expected_flow_kind

print("\nUnexpected FLOW_KIND values:")
print(unexpected_flow_kind)

# Check WELL_TYPE
actual_well_type = set(df["WELL_TYPE"].dropna().unique())

unexpected_well_type = actual_well_type - expected_well_type

print("\nUnexpected WELL_TYPE values:")
print(unexpected_well_type)

# Validation results
if len(unexpected_flow_kind) == 0 and len(unexpected_well_type) == 0:

    print("\nValidation passed:")
    print("All categorical values match the expected categories.")

else:

    print("\nValidation failed:")
    print("Unexpected categorical values detected.")

    # ==========================================
# RULE 11: NEGATIVE PHYSICAL MEASUREMENTS
# ==========================================

print("\n" + "=" * 50)
print("RULE 11: NEGATIVE PHYSICAL MEASUREMENTS")
print("=" * 50)

# Columns selected for investigation
measurement_columns = [
    "AVG_DOWNHOLE_PRESSURE",
    "AVG_DOWNHOLE_TEMPERATURE",
    "AVG_ANNULUS_PRESS",
    "AVG_CHOKE_SIZE_P",
    "AVG_WHP_P",
    "AVG_WHT_P",
    "DP_CHOKE_SIZE"
]

# Check negative values in each column
negative_counts = {}

for column in measurement_columns:

    negative_counts[column] = (df[column] < 0).sum()

# Display results
print("\nNegative values by measurement column:")

for column, count in negative_counts.items():

    print(f"{column}: {count}")

# Identify columns containing negative values
columns_with_negatives = [
    column
    for column, count in negative_counts.items()
    if count > 0
]

print("\nColumns containing negative values:")
print(columns_with_negatives)

# Display records if negative values exist
if columns_with_negatives:

    print("\nRecords requiring investigation:")

    for column in columns_with_negatives:

        flagged_records = df.loc[
            df[column] < 0,
            [
                "DATEPRD",
                "WELL_BORE_CODE",
                "FLOW_KIND",
                column
            ]
        ]

        print(f"\nNegative values in {column}:")
        print(flagged_records.to_string(index=False))

else:

    print("\nNo negative physical measurements detected.")

    print("\nValidation passed.")

    # ==========================================
# RULE 12: OPERATING HOURS WITH ZERO PRODUCTION
# ==========================================

print("\n" + "=" * 50)
print("RULE 12: OPERATING HOURS WITH ZERO PRODUCTION")
print("=" * 50)

# Select production records
production_records = df[
    df["FLOW_KIND"] == "production"
]

# Identify records with operating hours above zero
# but zero oil, gas, and water production
zero_production_records = production_records[
    (production_records["ON_STREAM_HRS"] > 0) &
    (production_records["BORE_OIL_VOL"] == 0) &
    (production_records["BORE_GAS_VOL"] == 0) &
    (production_records["BORE_WAT_VOL"] == 0)
]

# Display the number of flagged records
print("\nRecords with operating hours but zero production:")
print(len(zero_production_records))

# Display flagged records
if len(zero_production_records) > 0:

    print("\nRecords requiring investigation:")

    print(
        zero_production_records[
            [
                "DATEPRD",
                "WELL_BORE_CODE",
                "ON_STREAM_HRS",
                "BORE_OIL_VOL",
                "BORE_GAS_VOL",
                "BORE_WAT_VOL"
            ]
        ].to_string(index=False)
    )

else:

    print("\nNo records detected.")

    print("\nValidation passed.")

    # ==========================================
# RULE 13: MISSING DATE RECORDS BY WELL
# ==========================================

print("\n" + "=" * 50)
print("RULE 13: MISSING DATE RECORDS BY WELL")
print("=" * 50)

# Sort records by well and date
sorted_data = df.sort_values(
    by=["WELL_BORE_CODE", "DATEPRD"]
)

# Calculate the number of days between consecutive
# records for each well
date_gaps = sorted_data.groupby(
    "WELL_BORE_CODE"
)["DATEPRD"].diff()

# Identify gaps greater than one day
gap_records = sorted_data[
    date_gaps > pd.Timedelta(days=1)
].copy()

# Add the gap duration to the results
gap_records["GAP_DAYS"] = date_gaps[date_gaps > pd.Timedelta(days=1)].dt.days

# Display the number of gaps
print("\nNumber of date gaps detected:")
print(len(gap_records))

# Display gaps by well
print("\nDate gaps by well:")

print(
    gap_records.groupby("WELL_BORE_CODE").size()
)

# Display examples
if len(gap_records) > 0:

    print("\nExamples of date gaps:")

    print(
        gap_records[
            [
                "DATEPRD",
                "WELL_BORE_CODE",
                "GAP_DAYS"
            ]
        ].head(20).to_string(index=False)
    )

else:

    print("\nNo date gaps detected.")

    print("\nValidation passed.")

    # ==========================================
# RULE 14: CHOKE SIZE AND UNIT INVESTIGATION
# ==========================================

print("\n" + "=" * 50)
print("RULE 14: CHOKE SIZE AND UNIT INVESTIGATION")
print("=" * 50)

# Display unique measurement units
print("\nChoke size measurement units:")

print(df["AVG_CHOKE_UOM"].value_counts(dropna=False))

# Display minimum and maximum choke size values
print("\nChoke size statistics:")

print(df["AVG_CHOKE_SIZE_P"].describe())

# Examine choke size values grouped by measurement unit
print("\nChoke size statistics by unit:")

print(
    df.groupby("AVG_CHOKE_UOM", dropna=False)["AVG_CHOKE_SIZE_P"]
    .describe()
)

# ==================================================
# RULE 15: CHOKE SIZE RANGE VALIDATION
# ==================================================

print("\n" + "=" * 50)
print("RULE 15: CHOKE SIZE RANGE VALIDATION")
print("=" * 50)

invalid_choke = df[
    (df["AVG_CHOKE_SIZE_P"] < 0) |
    (df["AVG_CHOKE_SIZE_P"] > 100)
]

print("Choke size values outside 0–100%:")
print(len(invalid_choke))

if len(invalid_choke) > 0:
    print("\nRecords requiring investigation:")
    print(invalid_choke[
        ["DATEPRD", "WELL_BORE_CODE", "AVG_CHOKE_SIZE_P", "AVG_CHOKE_UOM"]
    ])

else:
    print("\nNo invalid choke size values detected.")
    print("Validation passed.")

    # ==================================================
# RULE 16: MISSING CRITICAL IDENTIFIERS
# ==================================================

print("\n" + "=" * 50)
print("RULE 16: MISSING CRITICAL IDENTIFIERS")
print("=" * 50)

critical_columns = [
    "DATEPRD",
    "WELL_BORE_CODE",
    "NPD_WELL_BORE_CODE",
    "FLOW_KIND"
]

missing_identifiers = df[critical_columns].isnull().sum()

print("\nMissing values by identifier column:")
print(missing_identifiers)

total_missing = missing_identifiers.sum()

print("\nTotal missing identifier values:")
print(total_missing)

if total_missing > 0:
    print("\nRecords requiring investigation:")

    flagged_records = df[
        df[critical_columns].isnull().any(axis=1)
    ]

    print(flagged_records[critical_columns])

else:
    print("\nNo missing critical identifiers detected.")
    print("Validation passed.")

    # ==================================================
# RULE 17: WELL IDENTIFIER CONSISTENCY
# ==================================================

print("\n" + "=" * 50)
print("RULE 17: WELL IDENTIFIER CONSISTENCY")
print("=" * 50)

well_mapping_check = df.groupby("WELL_BORE_CODE").agg(
    unique_well_codes=("NPD_WELL_BORE_CODE", "nunique"),
    unique_well_names=("NPD_WELL_BORE_NAME", "nunique")
)

inconsistent_wells = well_mapping_check[
    (well_mapping_check["unique_well_codes"] > 1) |
    (well_mapping_check["unique_well_names"] > 1)
]

print("\nWell identifier consistency results:")
print(well_mapping_check)

print("\nWells with inconsistent identifiers:")
print(inconsistent_wells)

if inconsistent_wells.empty:
    print("\nNo inconsistent well identifiers detected.")
    print("Validation passed.")

else:
    print("\nInvestigation required.")

    # ==================================================
# RULE 18: FIELD AND FACILITY CONSISTENCY
# ==================================================

print("\n" + "=" * 50)
print("RULE 18: FIELD AND FACILITY CONSISTENCY")
print("=" * 50)

field_facility_check = df.groupby("WELL_BORE_CODE").agg(
    unique_fields=("NPD_FIELD_NAME", "nunique"),
    unique_field_codes=("NPD_FIELD_CODE", "nunique"),
    unique_facilities=("NPD_FACILITY_NAME", "nunique"),
    unique_facility_codes=("NPD_FACILITY_CODE", "nunique")
)

inconsistent_mappings = field_facility_check[
    (field_facility_check > 1).any(axis=1)
]

print("\nField and facility mapping by well:")
print(field_facility_check)

print("\nWells with inconsistent field or facility mappings:")
print(inconsistent_mappings)

if inconsistent_mappings.empty:
    print("\nNo inconsistent field or facility mappings detected.")
    print("Validation passed.")

else:
    print("\nInvestigation required.")

    # ==================================================
# RULE 19: ZERO VALUES IN PHYSICAL MEASUREMENTS
# ==================================================

print("\n" + "=" * 50)
print("RULE 19: ZERO VALUES IN PHYSICAL MEASUREMENTS")
print("=" * 50)

physical_columns = [
    "AVG_DOWNHOLE_PRESSURE",
    "AVG_DOWNHOLE_TEMPERATURE",
    "AVG_DP_TUBING",
    "AVG_ANNULUS_PRESS",
    "AVG_WHP_P",
    "AVG_WHT_P",
    "DP_CHOKE_SIZE"
]

zero_counts = (df[physical_columns] == 0).sum()

print("\nNumber of zero values by measurement column:")
print(zero_counts)

print("\nTotal zero values across these columns:")
print(zero_counts.sum())

# ==================================================
# RULE 20: ZERO DOWNHOLE PRESSURE AND TEMPERATURE
# ==================================================

print("\n" + "=" * 50)
print("RULE 20: ZERO DOWNHOLE PRESSURE AND TEMPERATURE")
print("=" * 50)

zero_downhole = df[
    (df["AVG_DOWNHOLE_PRESSURE"] == 0) &
    (df["AVG_DOWNHOLE_TEMPERATURE"] == 0)
]

print("\nRecords where both measurements are zero:")
print(len(zero_downhole))

print("\nBreakdown by well:")
print(zero_downhole["WELL_BORE_CODE"].value_counts())

print("\nBreakdown by flow kind:")
print(zero_downhole["FLOW_KIND"].value_counts())

print("\nFirst 10 affected records:")
print(
    zero_downhole[
        [
            "DATEPRD",
            "WELL_BORE_CODE",
            "FLOW_KIND",
            "ON_STREAM_HRS",
            "AVG_DOWNHOLE_PRESSURE",
            "AVG_DOWNHOLE_TEMPERATURE"
        ]
    ].head(10)
)

# ==================================================
# RULE 21: INVESTIGATE ZERO DOWNHOLE MEASUREMENTS
# ==================================================

print("\n" + "=" * 50)
print("RULE 21: ZERO DOWNHOLE MEASUREMENTS AND PRODUCTION")
print("=" * 50)

# Select records where both downhole measurements are zero
zero_downhole = df[
    (df["AVG_DOWNHOLE_PRESSURE"] == 0) &
    (df["AVG_DOWNHOLE_TEMPERATURE"] == 0)
]

# Check operating hours and production volumes
print("\nOperating hours among affected records:")
print(zero_downhole["ON_STREAM_HRS"].describe())

print("\nProduction volume statistics among affected records:")
print(
    zero_downhole[
        ["BORE_OIL_VOL", "BORE_GAS_VOL", "BORE_WAT_VOL"]
    ].describe()
)

# Count records with zero operating hours
zero_hours = zero_downhole[
    zero_downhole["ON_STREAM_HRS"] == 0
]

print("\nAffected records with zero operating hours:")
print(len(zero_hours))

# Count records with positive operating hours
positive_hours = zero_downhole[
    zero_downhole["ON_STREAM_HRS"] > 0
]

print("\nAffected records with positive operating hours:")
print(len(positive_hours))


# ==================================================
# RULE 22: ZERO DOWNHOLE MEASUREMENTS BY WELL AND YEAR
# ==================================================

print("\n" + "=" * 50)
print("RULE 22: ZERO DOWNHOLE MEASUREMENTS BY WELL AND YEAR")
print("=" * 50)

# Select records where both downhole measurements are zero
zero_downhole_records = df[
    (df["AVG_DOWNHOLE_PRESSURE"] == 0) &
    (df["AVG_DOWNHOLE_TEMPERATURE"] == 0)
].copy()

# Extract the year from the production date
zero_downhole_records["YEAR"] = zero_downhole_records["DATEPRD"].dt.year

# Count affected records by well and year
zero_measurements_by_year = zero_downhole_records.pivot_table(
    index="WELL_BORE_CODE",
    columns="YEAR",
    values="DATEPRD",
    aggfunc="count",
    fill_value=0
)

print("\nNumber of records with zero downhole measurements by well and year:")
print(zero_measurements_by_year)

# Calculate the total affected records for each year
print("\nTotal affected records by year:")
print(zero_downhole_records.groupby("YEAR").size())

# ==================================================
# RULE 23: COMPARE ZERO DOWNHOLE MEASUREMENTS
# ==================================================

print("\n" + "=" * 50)
print("RULE 23: COMPARE ZERO DOWNHOLE MEASUREMENTS")
print("=" * 50)

# Select records where pressure and temperature are both zero
zero_downhole_records = df[
    (df["AVG_DOWNHOLE_PRESSURE"] == 0) &
    (df["AVG_DOWNHOLE_TEMPERATURE"] == 0)
].copy()

# Count zero values in other related measurements
measurement_columns = [
    "AVG_DOWNHOLE_PRESSURE",
    "AVG_DOWNHOLE_TEMPERATURE",
    "AVG_DP_TUBING"
]

print("\nZero values among affected records:")

for column in measurement_columns:
    zero_count = (zero_downhole_records[column] == 0).sum()
    print(f"{column}: {zero_count}")

# Check how many records have all three measurements equal to zero
all_three_zero = (
    (zero_downhole_records["AVG_DOWNHOLE_PRESSURE"] == 0) &
    (zero_downhole_records["AVG_DOWNHOLE_TEMPERATURE"] == 0) &
    (zero_downhole_records["AVG_DP_TUBING"] == 0)
)

print("\nRecords where all three measurements are zero:")
print(all_three_zero.sum())

# Check how many records have a non-zero tubing pressure difference
print("\nRecords where tubing pressure difference is not zero:")
print((zero_downhole_records["AVG_DP_TUBING"] != 0).sum())

# ==================================================
# RULE 24: CHECK OTHER MEASUREMENTS IN ZERO DOWNHOLE RECORDS
# ==================================================

print("\n" + "=" * 50)
print("RULE 24: OTHER MEASUREMENTS IN ZERO DOWNHOLE RECORDS")
print("=" * 50)

# Select records where both downhole measurements are zero
zero_downhole_records = df[
    (df["AVG_DOWNHOLE_PRESSURE"] == 0) &
    (df["AVG_DOWNHOLE_TEMPERATURE"] == 0)
]

# Identify other measurements to investigate
other_measurements = [
    "AVG_DP_TUBING",
    "AVG_ANNULUS_PRESS",
    "AVG_WHP_P",
    "AVG_WHT_P",
    "AVG_CHOKE_SIZE_P",
    "DP_CHOKE_SIZE"
]

# Count available, zero and missing values
for column in other_measurements:

    print(f"\n{column}")

    print("Available values:", zero_downhole_records[column].notna().sum())

    print("Missing values:", zero_downhole_records[column].isna().sum())

    print("Zero values:", (zero_downhole_records[column] == 0).sum())

    print("Non-zero values:", (zero_downhole_records[column].notna() &
                                (zero_downhole_records[column] != 0)).sum())

                                # ==================================================
# RULE 25: UNUSUALLY HIGH PRODUCTION VOLUMES
# ==================================================

print("\n" + "=" * 50)
print("RULE 25: UNUSUALLY HIGH PRODUCTION VOLUMES")
print("=" * 50)

# Select production records only
production_data = df[df["FLOW_KIND"] == "production"]

# Production columns to investigate
production_columns = [
    "BORE_OIL_VOL",
    "BORE_GAS_VOL",
    "BORE_WAT_VOL"
]

for column in production_columns:

    print(f"\nInvestigating: {column}")

    # Calculate quartiles
    Q1 = production_data[column].quantile(0.25)
    Q3 = production_data[column].quantile(0.75)

    # Calculate interquartile range
    IQR = Q3 - Q1

    # Calculate upper and lower limits
    lower_limit = Q1 - (1.5 * IQR)
    upper_limit = Q3 + (1.5 * IQR)

    # Identify unusual values
    outliers = production_data[
        (production_data[column] < lower_limit) |
        (production_data[column] > upper_limit)
    ]

    print("Lower limit:", round(lower_limit, 2))
    print("Upper limit:", round(upper_limit, 2))
    print("Number of flagged records:", len(outliers))

    if len(outliers) > 0:

        print("\nFirst 10 flagged records:")

        print(
            outliers[
                ["DATEPRD", "WELL_BORE_CODE", column]
            ].head(10)
        )

    else:

        print("No unusual values detected.")


# ==================================================
# RULE 26: PRODUCTION OUTLIERS BY WELL
# ==================================================

print("\n" + "=" * 50)
print("RULE 26: PRODUCTION OUTLIERS BY WELL")
print("=" * 50)

production_columns = [
    "BORE_OIL_VOL",
    "BORE_GAS_VOL",
    "BORE_WAT_VOL"
]

for column in production_columns:

    print(f"\nInvestigating: {column}")

    total_flagged = 0

    for well in df["WELL_BORE_CODE"].unique():

        well_data = df.loc[
            df["WELL_BORE_CODE"] == well, column
        ].dropna()

        Q1 = well_data.quantile(0.25)
        Q3 = well_data.quantile(0.75)

        IQR = Q3 - Q1

        lower_limit = Q1 - (1.5 * IQR)
        upper_limit = Q3 + (1.5 * IQR)

        outliers = well_data[
            (well_data < lower_limit) |
            (well_data > upper_limit)
        ]

        total_flagged += len(outliers)

        print(f"\nWell: {well}")
        print(f"Lower limit: {lower_limit:.2f}")
        print(f"Upper limit: {upper_limit:.2f}")
        print(f"Flagged records: {len(outliers)}")

    print(f"\nTotal flagged across all wells: {total_flagged}")

    # ==================================================
# RULE 27: INSPECT PRODUCTION OUTLIERS
# ==================================================

print("\n" + "=" * 50)
print("RULE 27: INSPECT PRODUCTION OUTLIERS")
print("=" * 50)

production_columns = [
    "BORE_OIL_VOL",
    "BORE_GAS_VOL",
    "BORE_WAT_VOL"
]

for column in production_columns:

    print(f"\nInvestigating: {column}")

    for well in df["WELL_BORE_CODE"].unique():

        well_data = df[
            df["WELL_BORE_CODE"] == well
        ].dropna(subset=[column])

        if len(well_data) < 4:
            continue

        Q1 = well_data[column].quantile(0.25)
        Q3 = well_data[column].quantile(0.75)

        IQR = Q3 - Q1

        lower_limit = Q1 - (1.5 * IQR)
        upper_limit = Q3 + (1.5 * IQR)

        outliers = well_data[
            (well_data[column] < lower_limit) |
            (well_data[column] > upper_limit)
        ]

        if not outliers.empty:

            print(f"\nWell: {well}")

            print(
                outliers[
                    [
                        "DATEPRD",
                        "WELL_BORE_CODE",
                        "ON_STREAM_HRS",
                        column
                    ]
                ].to_string(index=False)
            )

            # ==================================================
# RULE 28: INVESTIGATE PRODUCTION SPIKES
# ==================================================

print("\n" + "=" * 50)
print("RULE 28: INVESTIGATE PRODUCTION SPIKES")
print("=" * 50)

column = "BORE_OIL_VOL"
well = "NO 15/9-F-1 C"

well_data = df[
    df["WELL_BORE_CODE"] == well
].sort_values("DATEPRD").copy()

Q1 = well_data[column].quantile(0.25)
Q3 = well_data[column].quantile(0.75)

IQR = Q3 - Q1

upper_limit = Q3 + (1.5 * IQR)

outliers = well_data[
    well_data[column] > upper_limit
]

print(f"\nInvestigating well: {well}")
print(f"Upper outlier limit: {upper_limit:.2f}")
print(f"Number of flagged records: {len(outliers)}")

for index in outliers.index:

    position = well_data.index.get_loc(index)

    start = max(0, position - 2)
    end = min(len(well_data), position + 3)

    surrounding_records = well_data.iloc[start:end]

    print("\nProduction records surrounding an outlier:")
    print(
        surrounding_records[
            [
                "DATEPRD",
                "ON_STREAM_HRS",
                "BORE_OIL_VOL"
            ]
        ].to_string(index=False)
    )

    # ==================================================
# RULE 29: PRODUCTION VOLUME AND OPERATING HOURS
# ==================================================

print("\n" + "=" * 50)
print("RULE 29: PRODUCTION VOLUME AND OPERATING HOURS")
print("=" * 50)

# Select production records with positive operating hours
production_data = df[
    (df["FLOW_KIND"] == "production") &
    (df["ON_STREAM_HRS"] > 0)
].copy()

# Calculate production per operating hour
production_data["OIL_PER_HOUR"] = (
    production_data["BORE_OIL_VOL"] /
    production_data["ON_STREAM_HRS"]
)

production_data["GAS_PER_HOUR"] = (
    production_data["BORE_GAS_VOL"] /
    production_data["ON_STREAM_HRS"]
)

production_data["WATER_PER_HOUR"] = (
    production_data["BORE_WAT_VOL"] /
    production_data["ON_STREAM_HRS"]
)

# Display summary statistics
print("\nProduction per operating hour:")

print(
    production_data[
        [
            "OIL_PER_HOUR",
            "GAS_PER_HOUR",
            "WATER_PER_HOUR"
        ]
    ].describe()
)

# Display the 10 highest oil production rates
print("\n10 highest oil production rates per hour:")

print(
    production_data.nlargest(10, "OIL_PER_HOUR")[
        [
            "DATEPRD",
            "WELL_BORE_CODE",
            "ON_STREAM_HRS",
            "BORE_OIL_VOL",
            "OIL_PER_HOUR"
        ]
    ].to_string(index=False)
)

# ==================================================
# RULE 30: INVESTIGATE HIGH OIL PRODUCTION RATES
# ==================================================

print("\n" + "=" * 50)
print("RULE 30: INVESTIGATE HIGH OIL PRODUCTION RATES")
print("=" * 50)

# Select the 10 highest oil production rates
top_rates = production_data.nlargest(10, "OIL_PER_HOUR")

print("\nTop 10 oil production rates with operating details:")

print(
    top_rates[
        [
            "DATEPRD",
            "WELL_BORE_CODE",
            "ON_STREAM_HRS",
            "BORE_OIL_VOL",
            "OIL_PER_HOUR"
        ]
    ].to_string(index=False)
)

# Investigate records with unusually short operating hours
short_runtime = production_data[
    (production_data["ON_STREAM_HRS"] <= 1) &
    (production_data["OIL_PER_HOUR"] > 100)
]

print("\nRecords with 1 or fewer operating hours and oil rates above 100:")

print(
    short_runtime[
        [
            "DATEPRD",
            "WELL_BORE_CODE",
            "ON_STREAM_HRS",
            "BORE_OIL_VOL",
            "OIL_PER_HOUR"
        ]
    ].to_string(index=False)
)

# ==================================================
# RULE 31: OIL PRODUCTION RATE BY WELL
# ==================================================

print("\n" + "=" * 50)
print("RULE 31: OIL PRODUCTION RATE BY WELL")
print("=" * 50)

# Calculate oil production rate statistics for each well
oil_rate_by_well = production_data.groupby("WELL_BORE_CODE")[
    "OIL_PER_HOUR"
].agg(["count", "mean", "median", "min", "max"])

print("\nOil production rate statistics by well:")
print(oil_rate_by_well.round(2).to_string())

# ==================================================
# RULE 32: MISSING VALUES BY FLOW TYPE
# ==================================================

print("\n" + "=" * 50)
print("RULE 32: MISSING VALUES BY FLOW TYPE")
print("=" * 50)

# Separate production and injection records
production_rows = df[df["FLOW_KIND"] == "production"]
injection_rows = df[df["FLOW_KIND"] == "injection"]

# Compare missing values in each group
missing_by_flow = pd.DataFrame({
    "Production Missing": production_rows.isna().sum(),
    "Injection Missing": injection_rows.isna().sum()
})

print("\nMissing values by flow type:")
print(missing_by_flow[missing_by_flow.sum(axis=1) > 0].to_string())

print("\nTotal missing values in production records:")
print(production_rows.isna().sum().sum())

print("\nTotal missing values in injection records:")
print(injection_rows.isna().sum().sum())

# ==================================================
# RULE 33: MISSING VALUE PERCENTAGES BY FLOW TYPE
# ==================================================

print("\n" + "=" * 50)
print("RULE 33: MISSING VALUE PERCENTAGES BY FLOW TYPE")
print("=" * 50)

# Calculate percentage of missing values in each group
missing_percentage = pd.DataFrame({
    "Production Missing (%)": production_rows.isna().mean() * 100,
    "Injection Missing (%)": injection_rows.isna().mean() * 100
})

# Display columns with at least one missing value
missing_percentage = missing_percentage[
    missing_percentage.sum(axis=1) > 0
]

print("\nPercentage of missing values by flow type:")
print(missing_percentage.round(2).to_string())

# ==================================================
# RULE 34: INVESTIGATE MISSING ANNULUS PRESSURE
# ==================================================

print("\n" + "=" * 50)
print("RULE 34: INVESTIGATE MISSING ANNULUS PRESSURE")
print("=" * 50)

# Select production records
production_data_missing = df[
    df["FLOW_KIND"] == "production"
].copy()

# Identify records with missing annulus pressure
missing_annulus = production_data_missing[
    production_data_missing["AVG_ANNULUS_PRESS"].isna()
]

# Count missing records by well
missing_by_well = missing_annulus.groupby(
    "WELL_BORE_CODE"
).size()

print("\nMissing annulus pressure records by well:")
print(missing_by_well.to_string())

# Calculate missing percentage by well
missing_percentage_by_well = (
    production_data_missing.groupby("WELL_BORE_CODE")[
        "AVG_ANNULUS_PRESS"
    ].apply(lambda x: x.isna().mean() * 100)
)

print("\nMissing annulus pressure percentage by well:")
print(missing_percentage_by_well.round(2).to_string())

# Investigate missing records by year
missing_annulus["YEAR"] = missing_annulus["DATEPRD"].dt.year

missing_by_year = missing_annulus.groupby("YEAR").size()

print("\nMissing annulus pressure records by year:")
print(missing_by_year.to_string())

# ==================================================
# RULE 35: MISSING ANNULUS PRESSURE BY WELL AND YEAR
# ==================================================

print("\n" + "=" * 50)
print("RULE 35: MISSING ANNULUS PRESSURE BY WELL AND YEAR")
print("=" * 50)

# Create a copy of production records
annulus_analysis = production_data_missing.copy()

# Extract year
annulus_analysis["YEAR"] = annulus_analysis["DATEPRD"].dt.year

# Calculate missing percentages by well and year
missing_annulus_yearly = annulus_analysis.groupby(
    ["WELL_BORE_CODE", "YEAR"]
)["AVG_ANNULUS_PRESS"].apply(
    lambda x: x.isna().mean() * 100
).unstack()

print("\nPercentage of missing annulus pressure by well and year:")
print(missing_annulus_yearly.round(2).to_string())

# Calculate the number of missing records by well and year
missing_annulus_counts = annulus_analysis.groupby(
    ["WELL_BORE_CODE", "YEAR"]
)["AVG_ANNULUS_PRESS"].apply(
    lambda x: x.isna().sum()
).unstack()

print("\nNumber of missing records by well and year:")
print(missing_annulus_counts.fillna(0).astype(int).to_string())

# ==================================================
# RULE 36: CONTINUOUS PERIODS OF MISSING ANNULUS PRESSURE
# ==================================================

print("\n" + "=" * 50)
print("RULE 36: CONTINUOUS PERIODS OF MISSING ANNULUS PRESSURE")
print("=" * 50)

# Select records where annulus pressure is missing
missing_annulus_records = production_data_missing[
    production_data_missing["AVG_ANNULUS_PRESS"].isna()
].copy()

# Sort records by well and date
missing_annulus_records = missing_annulus_records.sort_values(
    ["WELL_BORE_CODE", "DATEPRD"]
)

# Investigate missing periods separately for each well
for well, group in missing_annulus_records.groupby("WELL_BORE_CODE"):

    dates = group["DATEPRD"].sort_values().reset_index(drop=True)

    # Identify gaps between missing dates
    date_difference = dates.diff().dt.days

    # Start a new period when the gap exceeds one day
    period_id = (date_difference > 1).cumsum()

    # Summarize each continuous period
    missing_periods = dates.groupby(period_id).agg(
        START_DATE="min",
        END_DATE="max",
        MISSING_RECORDS="count"
    )

    print(f"\nWell: {well}")
    print(missing_periods.to_string())

    # ==================================================
# RULE 37: INVESTIGATE MISSING ANNULUS PRESSURE
# DURING WELL OPERATIONS
# ==================================================

print("\n" + "=" * 50)
print("RULE 37: MISSING ANNULUS PRESSURE DURING OPERATIONS")
print("=" * 50)

# Select production records with missing annulus pressure
missing_annulus_records = production_data_missing[
    production_data_missing["AVG_ANNULUS_PRESS"].isna()
].copy()

# Summarize operational activity for each affected well
annulus_investigation = missing_annulus_records.groupby(
    "WELL_BORE_CODE"
).agg(
    MISSING_RECORDS=("DATEPRD", "count"),
    AVG_OPERATING_HOURS=("ON_STREAM_HRS", "mean"),
    ZERO_OPERATING_HOURS=(
        "ON_STREAM_HRS",
        lambda x: (x == 0).sum()
    ),
    RECORDS_WITH_POSITIVE_OIL=(
        "BORE_OIL_VOL",
        lambda x: (x > 0).sum()
    ),
    TOTAL_OIL_PRODUCTION=("BORE_OIL_VOL", "sum"),
    TOTAL_GAS_PRODUCTION=("BORE_GAS_VOL", "sum"),
    TOTAL_WATER_PRODUCTION=("BORE_WAT_VOL", "sum")
)

print("\nOperational activity during missing annulus pressure:")
print(annulus_investigation.round(2).to_string())

# Check whether other pressure measurements were also missing
other_pressure_columns = [
    "AVG_DOWNHOLE_PRESSURE",
    "AVG_DP_TUBING",
    "AVG_WHP_P",
    "AVG_WHT_P"
]

print("\nMissing other pressure measurements during these records:")

for column in other_pressure_columns:

    missing_count = missing_annulus_records[column].isna().sum()

    print(f"{column}: {missing_count}")

    # ==================================================
# RULE 38: COMPARE SENSOR AVAILABILITY BY WELL
# DURING MISSING ANNULUS PRESSURE
# ==================================================

print("\n" + "=" * 50)
print("RULE 38: SENSOR AVAILABILITY BY WELL")
print("=" * 50)

sensor_columns = [
    "AVG_DOWNHOLE_PRESSURE",
    "AVG_DOWNHOLE_TEMPERATURE",
    "AVG_DP_TUBING",
    "AVG_WHP_P",
    "AVG_WHT_P",
    "AVG_CHOKE_SIZE_P",
    "DP_CHOKE_SIZE"
]

for well, group in missing_annulus_records.groupby("WELL_BORE_CODE"):

    print(f"\nWell: {well}")
    print(f"Records with missing annulus pressure: {len(group)}")

    for column in sensor_columns:

        available = group[column].notna().sum()
        missing = group[column].isna().sum()

        availability_percentage = (
            available / len(group) * 100
        )

        print(
            f"{column}: "
            f"Available = {available}, "
            f"Missing = {missing}, "
            f"Availability = {availability_percentage:.2f}%"
        )

        # ==================================================
# RULE 39: MONTHLY PATTERNS OF MISSING ANNULUS PRESSURE
# ==================================================

print("\n" + "=" * 50)
print("RULE 39: MONTHLY MISSING ANNULUS PRESSURE")
print("=" * 50)

monthly_missing = missing_annulus_records.copy()

monthly_missing["YEAR_MONTH"] = (
    monthly_missing["DATEPRD"].dt.to_period("M")
)

monthly_summary = (
    monthly_missing.groupby(
        ["WELL_BORE_CODE", "YEAR_MONTH"]
    )
    .agg(
        MISSING_RECORDS=("DATEPRD", "count"),
        AVG_OPERATING_HOURS=("ON_STREAM_HRS", "mean"),
        RECORDS_WITH_POSITIVE_OIL=(
            "BORE_OIL_VOL",
            lambda x: (x > 0).sum()
        ),
        TOTAL_OIL_PRODUCTION=("BORE_OIL_VOL", "sum"),
        TOTAL_GAS_PRODUCTION=("BORE_GAS_VOL", "sum")
    )
    .reset_index()
)

print("\nMonthly summary of missing annulus pressure:")

print(monthly_summary.to_string(index=False))

# ==================================================
# RULE 40: CONSOLIDATED DATA QUALITY FLAGS
# ==================================================

print("\n" + "=" * 50)
print("RULE 40: CONSOLIDATED DATA QUALITY FLAGS")
print("=" * 50)

# Create a separate copy for quality assessment
quality_data = df.copy()

# Flag negative production volumes
quality_data["FLAG_NEGATIVE_PRODUCTION"] = (
    (quality_data["BORE_OIL_VOL"] < 0) |
    (quality_data["BORE_GAS_VOL"] < 0) |
    (quality_data["BORE_WAT_VOL"] < 0)
)

# Flag operating hours above 24
quality_data["FLAG_HOURS_ABOVE_24"] = (
    quality_data["ON_STREAM_HRS"] > 24
)

# Flag zero operating hours with positive production
quality_data["FLAG_ZERO_HOURS_POSITIVE_PRODUCTION"] = (
    (quality_data["ON_STREAM_HRS"] == 0) &
    (
        (quality_data["BORE_OIL_VOL"] > 0) |
        (quality_data["BORE_GAS_VOL"] > 0) |
        (quality_data["BORE_WAT_VOL"] > 0)
    )
)

# Flag FLOW_KIND and WELL_TYPE inconsistencies
quality_data["FLAG_FLOW_TYPE_MISMATCH"] = (
    (
        (quality_data["FLOW_KIND"] == "production") &
        (quality_data["WELL_TYPE"] != "OP")
    ) |
    (
        (quality_data["FLOW_KIND"] == "injection") &
        (quality_data["WELL_TYPE"] != "WI")
    )
)

# Flag missing annulus pressure in production records
quality_data["FLAG_MISSING_ANNULUS_PRODUCTION"] = (
    (quality_data["FLOW_KIND"] == "production") &
    (quality_data["AVG_ANNULUS_PRESS"].isna())
)

# Summarize all flags
flag_columns = [
    "FLAG_NEGATIVE_PRODUCTION",
    "FLAG_HOURS_ABOVE_24",
    "FLAG_ZERO_HOURS_POSITIVE_PRODUCTION",
    "FLAG_FLOW_TYPE_MISMATCH",
    "FLAG_MISSING_ANNULUS_PRODUCTION"
]

print("\nSummary of flagged records:")

for flag in flag_columns:
    count = quality_data[flag].sum()

    percentage = (
        count / len(quality_data) * 100
    )

    print(f"{flag}: {count} records ({percentage:.2f}%)")

# Count records with at least one flag
quality_data["FLAG_ANY_ISSUE"] = (
    quality_data[flag_columns].any(axis=1)
)

print(
    "\nRecords with at least one quality flag:",
    quality_data["FLAG_ANY_ISSUE"].sum()
)

print(
    "Records without these flags:",
    (~quality_data["FLAG_ANY_ISSUE"]).sum()
)

# Display records requiring investigation
flagged_records = quality_data[
    quality_data["FLAG_ANY_ISSUE"]
]

print("\nFirst 10 flagged records:")

print(
    flagged_records[
        ["DATEPRD", "WELL_BORE_CODE", "FLOW_KIND",
         "WELL_TYPE", "ON_STREAM_HRS",
         "BORE_OIL_VOL", "BORE_GAS_VOL",
         "BORE_WAT_VOL", "AVG_ANNULUS_PRESS",
         *flag_columns]
    ].head(10).to_string(index=False)
)

# ==================================================
# RULE 41: CLEAN BOOLEAN FLAGS AND CHECK OVERLAPS
# ==================================================

print("\n" + "=" * 50)
print("RULE 41: BOOLEAN FLAGS AND OVERLAPPING ISSUES")
print("=" * 50)

# Replace missing flag values with False
quality_data[flag_columns] = (
    quality_data[flag_columns]
    .fillna(False)
    .astype(bool)
)

# Recalculate combined flag
quality_data["FLAG_ANY_ISSUE"] = (
    quality_data[flag_columns].any(axis=1)
)

# Count how many issues each record has
quality_data["NUMBER_OF_FLAGS"] = (
    quality_data[flag_columns].sum(axis=1)
)

print("\nRecords by number of quality flags:")

print(
    quality_data["NUMBER_OF_FLAGS"]
    .value_counts()
    .sort_index()
)

print("\nRecords with multiple quality flags:")

multiple_flags = quality_data[
    quality_data["NUMBER_OF_FLAGS"] > 1
]

print("Number of records:", len(multiple_flags))

print(
    multiple_flags[
        ["DATEPRD", "WELL_BORE_CODE",
         "FLOW_KIND", "WELL_TYPE",
         "NUMBER_OF_FLAGS", *flag_columns]
    ].to_string(index=False)
)

print("\nFinal consolidated flag summary:")

for flag in flag_columns:

    count = quality_data[flag].sum()

    percentage = count / len(quality_data) * 100

    print(f"{flag}: {count} ({percentage:.2f}%)")

print(
    "\nTotal unique records requiring investigation:",
    quality_data["FLAG_ANY_ISSUE"].sum()
)

# ==================================================
# RULE 42: EXPORT DATA QUALITY INVESTIGATION REPORT
# ==================================================

print("\n" + "=" * 50)
print("RULE 42: EXPORT DATA QUALITY REPORT")
print("=" * 50)

# Create a summary of each quality flag
flag_summary = []

flag_descriptions = {
    "FLAG_NEGATIVE_PRODUCTION":
        "One or more production volumes are negative.",

    "FLAG_HOURS_ABOVE_24":
        "Operating hours exceed 24 hours in a daily record.",

    "FLAG_ZERO_HOURS_POSITIVE_PRODUCTION":
        "Zero operating hours recorded despite positive production.",

    "FLAG_FLOW_TYPE_MISMATCH":
        "FLOW_KIND does not agree with WELL_TYPE.",

    "FLAG_MISSING_ANNULUS_PRODUCTION":
        "Annulus pressure is missing in a production record."
}

for flag in flag_columns:

    flagged_count = quality_data[flag].sum()

    percentage = (
        flagged_count / len(quality_data) * 100
    )

    flag_summary.append({
        "Quality Issue": flag,
        "Description": flag_descriptions[flag],
        "Flagged Records": flagged_count,
        "Percentage of Dataset": round(percentage, 2)
    })

flag_summary_df = pd.DataFrame(flag_summary)

# Create the flagged records worksheet
flagged_records = quality_data[
    quality_data["FLAG_ANY_ISSUE"]
].copy()

# Create a definitions worksheet
flag_definitions = pd.DataFrame({
    "Flag Name": flag_columns,
    "Description": [
        flag_descriptions[flag]
        for flag in flag_columns
    ],
    "Investigation Recommendation": [
        "Check source records and production reporting.",
        "Review daily reporting convention and source data.",
        "Verify operating hours and production records.",
        "Check well classification and flow type.",
        "Investigate sensor data availability and reporting."
    ]
})

# Export all report sheets to Excel
output_file = "data_quality_review.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

    flag_summary_df.to_excel(
        writer,
        sheet_name="Quality Summary",
        index=False
    )

    flagged_records.to_excel(
        writer,
        sheet_name="Flagged Records",
        index=False
    )

    quality_data.to_excel(
        writer,
        sheet_name="All Records With Flags",
        index=False
    )

    flag_definitions.to_excel(
        writer,
        sheet_name="Flag Definitions",
        index=False
    )

print("\nExcel report successfully created!")

print("File name:", output_file)

print("Total records in original dataset:", len(df))

print("Records requiring investigation:", len(flagged_records))

print("Number of report sheets: 4")

print("\nQuality summary:")
print(flag_summary_df.to_string(index=False))

# ==================================================
# RULE 43: FORMAT EXCEL DATA QUALITY REPORT
# ==================================================

from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

print("\n" + "=" * 50)
print("RULE 43: FORMAT EXCEL REPORT")
print("=" * 50)

# Open the Excel report we just created
wb = load_workbook("data_quality_review.xlsx")

# Define professional header styling
header_fill = PatternFill(
    fill_type="solid",
    fgColor="1F4E78"
)

header_font = Font(
    bold=True,
    color="FFFFFF",
    size=11
)

# Format each worksheet
for ws in wb.worksheets:

    # Style header row
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
            wrap_text=True
        )

    # Freeze the header row
    ws.freeze_panes = "A2"

    # Add filters
    ws.auto_filter.ref = ws.dimensions

    # Adjust column widths automatically
    for column_cells in ws.columns:

        column_letter = get_column_letter(
            column_cells[0].column
        )

        max_length = 0

        # Check a maximum of 5,000 rows per column
        for cell in column_cells[:5000]:

            if cell.value is not None:
                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        adjusted_width = min(max_length + 2, 35)

        ws.column_dimensions[column_letter].width = (
            max(adjusted_width, 12)
        )

    # Set header height
    ws.row_dimensions[1].height = 35

    # Align data vertically
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(
                vertical="center"
            )

# Format percentages in Quality Summary
summary_ws = wb["Quality Summary"]

for cell in summary_ws["D"][1:]:
    cell.number_format = '0.00"%"'

# Highlight flagged records in the Flagged Records sheet
flagged_ws = wb["Flagged Records"]

warning_fill = PatternFill(
    fill_type="solid",
    fgColor="FFF2CC"
)

for row in flagged_ws.iter_rows(min_row=2):
    for cell in row:
        cell.fill = warning_fill

# Highlight TRUE flag cells in the complete dataset
all_flags_ws = wb["All Records With Flags"]

for column in range(1, all_flags_ws.max_column + 1):

    header = all_flags_ws.cell(
        row=1,
        column=column
    ).value

    if header and str(header).startswith("FLAG_"):

        for row in range(2, all_flags_ws.max_row + 1):

            cell = all_flags_ws.cell(
                row=row,
                column=column
            )

            if cell.value is True:
                cell.fill = warning_fill

# Save the formatted workbook
wb.save("data_quality_review.xlsx")

print("\nExcel report formatted successfully!")
print("Headers styled")
print("Filters added")
print("Header rows frozen")
print("Column widths adjusted")
print("Flagged records highlighted")
print("Workbook saved: data_quality_review.xlsx")

# ==================================================
# RULE 44: VERIFY EXCEL REPORT
# ==================================================

from openpyxl import load_workbook

print("\n" + "=" * 50)
print("RULE 44: VERIFY EXCEL REPORT")
print("=" * 50)

report_file = "data_quality_review.xlsx"

wb_check = load_workbook(report_file, data_only=True)

print("\nAvailable worksheets:")
for sheet in wb_check.sheetnames:
    print(f"- {sheet}")

print("\nWorksheet dimensions:")

for ws in wb_check.worksheets:
    print(f"{ws.title}: {ws.max_row} rows, {ws.max_column} columns")

# Check flagged records sheet
flagged_sheet = wb_check["Flagged Records"]

print("\nFlagged records report check:")
print("Total records in report:", flagged_sheet.max_row - 1)

# Check summary sheet
summary_sheet = wb_check["Quality Summary"]

print("\nQuality summary:")
for row in summary_sheet.iter_rows(min_row=2, values_only=True):
    print(row)

print("\nReport verification completed!")

# ==================================================
# RULE 45: CREATE CLEANING WORKSPACE
# ==================================================

print("\n" + "=" * 50)
print("RULE 45: CREATE CLEANING WORKSPACE")
print("=" * 50)

# Preserve the original dataset
raw_data = df.copy(deep=True)

# Create a separate copy for cleaning
cleaned_data = raw_data.copy(deep=True)

# Identify quality flag columns
flag_columns_to_copy = [
    col for col in quality_data.columns
    if col.startswith("FLAG_") or col in ["NUMBER_OF_FLAGS"]
]

# Transfer quality flags into the cleaning dataset
cleaned_data[flag_columns_to_copy] = quality_data[
    flag_columns_to_copy
].copy()

print("\nWorkspace successfully created!")

print("\nDataset sizes:")
print("Original data:", raw_data.shape)
print("Quality data:", quality_data.shape)
print("Cleaning data:", cleaned_data.shape)

print("\nQuality flags transferred:")
for column in flag_columns_to_copy:
    print("-", column)

print("\nOriginal data preserved:", raw_data.equals(df))

print("\nNo data values have been modified.")

# ==================================================
# RULE 46: AUDIT THE CLEANING WORKSPACE
# ==================================================

print("\n" + "=" * 50)
print("RULE 46: AUDIT THE CLEANING WORKSPACE")
print("=" * 50)

# Confirm original columns are unchanged
original_columns_preserved = (
    cleaned_data[raw_data.columns].equals(raw_data)
)

print("\nOriginal data integrity:")
print("Original columns preserved:", original_columns_preserved)

# Check quality flag columns
print("\nQuality flag verification:")

for column in flag_columns_to_copy:
    print(
        f"{column}: "
        f"{cleaned_data[column].dtype}"
    )

# Count flagged records
print("\nFlagged record counts:")

for column in flag_columns_to_copy:
    if column.startswith("FLAG_"):
        print(
            f"{column}: "
            f"{cleaned_data[column].sum()}"
        )

# Count records requiring investigation
print("\nRecords requiring investigation:")
print(cleaned_data["FLAG_ANY_ISSUE"].sum())

# Check the number of flags per record
print("\nRecords by number of flags:")

print(
    cleaned_data["NUMBER_OF_FLAGS"]
    .value_counts()
    .sort_index()
)

# Final integrity check
print("\nCleaning workspace audit:")

if original_columns_preserved:
    print("PASS: Original data values remain unchanged.")
else:
    print("WARNING: Original data values have changed.")

if cleaned_data["FLAG_ANY_ISSUE"].sum() == 1312:
    print("PASS: Quality flags transferred correctly.")
else:
    print("WARNING: Flagged record count differs.")

print("\nAudit completed.")

# ==================================================
# RULE 47: INSPECT DATA TYPES BEFORE CLEANING
# ==================================================

print("\n" + "=" * 50)
print("RULE 47: INSPECT DATA TYPES BEFORE CLEANING")
print("=" * 50)

print("\nColumn data types:")

print(cleaned_data.dtypes)

print("\nDate column information:")

print("DATEPRD data type:", cleaned_data["DATEPRD"].dtype)

print("\nText columns:")

text_columns = cleaned_data.select_dtypes(
    include=["object", "string"]
).columns

for column in text_columns:
    print(f"{column}: {cleaned_data[column].dtype}")

print("\nNumeric columns:")

numeric_columns = cleaned_data.select_dtypes(
    include=["number"]
).columns

for column in numeric_columns:
    print(f"{column}: {cleaned_data[column].dtype}")

print("\nRule 47 completed.")

# ==================================================
# RULE 48: CREATE CLEANING ACTION LOG
# ==================================================

print("\n" + "=" * 50)
print("RULE 48: CREATE CLEANING ACTION LOG")
print("=" * 50)

cleaning_actions = [
    {
        "Issue": "Negative production volumes",
        "Column": "BORE_WAT_VOL",
        "Records_Affected": 4,
        "Action": "Retain original values and flag",
        "Reason": "Negative values require engineering/source verification.",
        "Status": "Pending investigation"
    },
    {
        "Issue": "Operating hours above 24",
        "Column": "ON_STREAM_HRS",
        "Records_Affected": 20,
        "Action": "Retain original values and flag",
        "Reason": "Possible reporting anomalies; do not cap without evidence.",
        "Status": "Pending investigation"
    },
    {
        "Issue": "Zero operating hours with positive production",
        "Column": "ON_STREAM_HRS",
        "Records_Affected": 3,
        "Action": "Retain original values and flag",
        "Reason": "Production and operating-hour records conflict.",
        "Status": "Pending investigation"
    },
    {
        "Issue": "Flow type and well type mismatch",
        "Column": "FLOW_KIND / WELL_TYPE",
        "Records_Affected": 18,
        "Action": "Retain original values and flag",
        "Reason": "Classification requires verification.",
        "Status": "Pending investigation"
    },
    {
        "Issue": "Missing annulus pressure",
        "Column": "AVG_ANNULUS_PRESS",
        "Records_Affected": 1271,
        "Action": "Retain missing values",
        "Reason": "No reliable basis for imputing sensor measurements.",
        "Status": "Documented"
    },
    {
        "Issue": "Missing injection volumes in production records",
        "Column": "BORE_WI_VOL",
        "Records_Affected": 9146,
        "Action": "Retain missing values",
        "Reason": "Injection volume is not applicable to most production records.",
        "Status": "Documented"
    },
    {
        "Issue": "Missing production volumes in injection records",
        "Column": "BORE_OIL_VOL / BORE_GAS_VOL / BORE_WAT_VOL",
        "Records_Affected": 6473,
        "Action": "Retain missing values",
        "Reason": "Production volumes are not applicable to injection records.",
        "Status": "Documented"
    },
    {
        "Issue": "Missing sensor measurements",
        "Column": "Pressure / temperature measurements",
        "Records_Affected": "Multiple",
        "Action": "Retain missing values",
        "Reason": "Imputation could create inaccurate operational measurements.",
        "Status": "Documented"
    },
    {
        "Issue": "Production outliers",
        "Column": "BORE_OIL_VOL / BORE_GAS_VOL / BORE_WAT_VOL",
        "Records_Affected": "Multiple",
        "Action": "Retain values",
        "Reason": "High values may represent genuine production events.",
        "Status": "Investigated; no automatic removal"
    },
    {
        "Issue": "Date gaps",
        "Column": "DATEPRD",
        "Records_Affected": 99,
        "Action": "Retain dates",
        "Reason": "Missing dates do not automatically indicate erroneous records.",
        "Status": "Documented"
    }
]

cleaning_log = pd.DataFrame(cleaning_actions)

print("\nCleaning Action Log:")
print(cleaning_log.to_string(index=False))

print("\nTotal documented cleaning decisions:", len(cleaning_log))

print("\nRule 48 completed.")

# ==================================================
# RULE 49: INSPECT TEXT VALUES BEFORE STANDARDISATION
# ==================================================

print("\n" + "=" * 50)
print("RULE 49: INSPECT TEXT VALUES BEFORE STANDARDISATION")
print("=" * 50)

text_columns = cleaned_data.select_dtypes(include=["str"]).columns

for column in text_columns:

    print(f"\nColumn: {column}")

    print("Unique values:")
    print(cleaned_data[column].value_counts(dropna=False).to_string())

    # Check for leading or trailing spaces
    whitespace_records = cleaned_data[
        cleaned_data[column].str.strip() != cleaned_data[column]
    ]

    print(
        "Records with leading or trailing spaces:",
        len(whitespace_records)
    )

print("\nRule 49 completed.")

# ==================================================
# RULE 50: FINAL TEXT STANDARDISATION CHECK
# ==================================================

print("\n" + "=" * 50)
print("RULE 50: FINAL TEXT STANDARDISATION CHECK")
print("=" * 50)

text_columns = cleaned_data.select_dtypes(include=["str"]).columns

for column in text_columns:

    non_missing = cleaned_data[column].dropna()

    whitespace_records = non_missing[
        non_missing.str.strip() != non_missing
    ]

    print(f"\nColumn: {column}")
    print("Actual whitespace inconsistencies:", len(whitespace_records))

print("\nRule 50 completed.")

# ==================================================
# RULE 51: EXPORT CLEANED DATASET
# ==================================================

print("\n" + "=" * 50)
print("RULE 51: EXPORT CLEANED DATASET")
print("=" * 50)

cleaned_data.to_excel(
    "cleaned_production_data.xlsx",
    index=False
)

print("\nCleaned dataset successfully exported!")
print("File name: cleaned_production_data.xlsx")
print("Rows:", len(cleaned_data))
print("Columns:", len(cleaned_data.columns))
print("Original columns:", len(raw_data.columns))
print("Added quality columns:", len(cleaned_data.columns) - len(raw_data.columns))

print("\nExport completed.")

# ==================================================
# RULE 52: VERIFY CLEANED DATA EXPORT
# ==================================================

print("\n" + "=" * 50)
print("RULE 52: VERIFY CLEANED DATA EXPORT")
print("=" * 50)

exported_data = pd.read_excel("cleaned_production_data.xlsx")

print("\nExported dataset shape:")
print(exported_data.shape)

print("\nOriginal columns preserved:")
print(all(col in exported_data.columns for col in raw_data.columns))

print("\nQuality flags preserved:")

for column in flag_columns_to_copy:
    print(f"{column}: {column in exported_data.columns}")

print("\nTotal flagged records in exported file:")
print(exported_data["FLAG_ANY_ISSUE"].sum())

print("\nFlag counts in exported file:")

for column in flag_columns:
    print(f"{column}: {exported_data[column].sum()}")

print("\nExport verification completed.")

# ==================================================
# RULE 53: FINAL CLEANING AUDIT
# ==================================================

print("\n" + "=" * 50)
print("RULE 53: FINAL CLEANING AUDIT")
print("=" * 50)

# Check original data against cleaned workspace
original_columns = raw_data.columns.tolist()

original_data_unchanged = raw_data.equals(
    cleaned_data[original_columns]
)

print("\nOriginal data integrity:")
print("Original values unchanged:", original_data_unchanged)

# Check exported file against cleaning workspace
exported_data = pd.read_excel(
    "cleaned_production_data.xlsx"
)

export_matches_workspace = cleaned_data.equals(
    exported_data
)

print("\nExport verification:")
print("Export matches cleaning workspace:", export_matches_workspace)

# Final record count
print("\nFinal dataset:")
print("Rows:", len(exported_data))
print("Columns:", len(exported_data.columns))

# Final issue count
print("\nRecords requiring investigation:")
print(
    exported_data["FLAG_ANY_ISSUE"].sum()
)

# Final audit status
if original_data_unchanged and export_matches_workspace:
    print("\nFINAL AUDIT: PASS")
else:
    print("\nFINAL AUDIT: CHECK REQUIRED")

print("\nRule 53 completed.")


# ==================================================
# RULE 54: INVESTIGATE EXPORT DIFFERENCES
# ==================================================

print("\n" + "=" * 50)
print("RULE 54: INVESTIGATE EXPORT DIFFERENCES")
print("=" * 50)

# Compare column data types
print("\nColumns with different data types:")

for col in cleaned_data.columns:
    if cleaned_data[col].dtype != exported_data[col].dtype:
        print(
            f"{col}: "
            f"Workspace = {cleaned_data[col].dtype}, "
            f"Export = {exported_data[col].dtype}"
        )

# Compare actual values, allowing for missing values
print("\nColumns with different values:")

for col in cleaned_data.columns:
    differences = ~(
        cleaned_data[col].eq(exported_data[col])
        | (cleaned_data[col].isna() & exported_data[col].isna())
    )

    difference_count = differences.sum()

    if difference_count > 0:
        print(f"\nColumn: {col}")
        print("Different records:", difference_count)

        print(
            "Examples from workspace:",
            cleaned_data.loc[differences, col].head(3).tolist()
        )

        print(
            "Examples from exported file:",
            exported_data.loc[differences, col].head(3).tolist()
        )

print("\nRule 54 completed.")



# ==================================================
# RULE 55: FINAL AUDIT WITH NUMERICAL TOLERANCE
# ==================================================

print("\n" + "=" * 50)
print("RULE 55: FINAL AUDIT WITH NUMERICAL TOLERANCE")
print("=" * 50)

# Compare original columns
original_columns = raw_data.columns.tolist()

# Check original data integrity
original_data_unchanged = raw_data.equals(
    cleaned_data[original_columns]
)

# Compare exported dataset with cleaning workspace
exported_data = pd.read_excel(
    "cleaned_production_data.xlsx"
)

# Check column names and order
columns_match = (
    cleaned_data.columns.tolist()
    == exported_data.columns.tolist()
)

# Check dataset dimensions
shape_matches = cleaned_data.shape == exported_data.shape

# Separate numerical and non-numerical columns
numeric_columns = cleaned_data.select_dtypes(
    include=["number"]
).columns.tolist()

other_columns = [
    col for col in cleaned_data.columns
    if col not in numeric_columns
]

# Compare numerical values with a small tolerance
numeric_values_match = np.allclose(
    cleaned_data[numeric_columns].to_numpy(dtype=float),
    exported_data[numeric_columns].to_numpy(dtype=float),
    rtol=1e-10,
    atol=1e-10,
    equal_nan=True
)

# Compare dates, text values and Boolean flags
other_values_match = cleaned_data[other_columns].equals(
    exported_data[other_columns]
)

# Final results
print("\nOriginal data integrity:")
print("Original values unchanged:", original_data_unchanged)

print("\nExport verification:")
print("Column names match:", columns_match)
print("Dataset dimensions match:", shape_matches)
print("Numerical values match within tolerance:", numeric_values_match)
print("Dates, text and flags match:", other_values_match)

print("\nFinal dataset:")
print("Rows:", len(exported_data))
print("Columns:", len(exported_data.columns))

print("\nRecords requiring investigation:")
print(exported_data["FLAG_ANY_ISSUE"].sum())

# Final audit status
if all([
    original_data_unchanged,
    columns_match,
    shape_matches,
    numeric_values_match,
    other_values_match
]):
    print("\nFINAL AUDIT: PASS")
else:
    print("\nFINAL AUDIT: CHECK REQUIRED")

print("\nRule 55 completed.")
