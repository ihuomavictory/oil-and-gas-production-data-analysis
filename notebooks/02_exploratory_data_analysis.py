import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

print("=" * 50)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 50)


# Load the cleaned dataset
df = pd.read_excel("cleaned_production_data.xlsx")

print("\nDataset successfully loaded!")

# Display dataset dimensions
print("Number of rows and columns:", df.shape)

# Display the first 5 records
print("\nFirst 5 records:")
print(df.head())


# ==========================================
# 1. OVERALL DATASET PROFILE
# ==========================================

print("\n" + "=" * 50)
print("OVERALL DATASET PROFILE")
print("=" * 50)

# Date range
print("\nProduction date range:")
print("Start date:", df["DATEPRD"].min())
print("End date:", df["DATEPRD"].max())

# Number of unique wells
print("\nNumber of unique wells:")
print(df["WELL_BORE_CODE"].nunique())

# Records per well
print("\nRecords per well:")
print(df["WELL_BORE_CODE"].value_counts())

# Production and injection records
print("\nRecords by flow type:")
print(df["FLOW_KIND"].value_counts())

# Well classifications
print("\nRecords by well type:")
print(df["WELL_TYPE"].value_counts())

# Total production volumes
production_data = df[df["FLOW_KIND"] == "production"].copy()

print("\nTotal production volumes:")
print("Oil:", production_data["BORE_OIL_VOL"].sum())
print("Gas:", production_data["BORE_GAS_VOL"].sum())
print("Water:", production_data["BORE_WAT_VOL"].sum())

# ==========================================
# 2. PRODUCTION BY WELL
# ==========================================

print("\n" + "=" * 50)
print("PRODUCTION BY WELL")
print("=" * 50)

# Group production records by well
well_production = production_data.groupby("WELL_BORE_CODE")[
    ["BORE_OIL_VOL", "BORE_GAS_VOL", "BORE_WAT_VOL"]
].sum()

# Sort wells by total oil production
well_production = well_production.sort_values(
    by="BORE_OIL_VOL",
    ascending=False
)

print("\nTotal production by well:")
print(well_production)

# ==========================================
# 3. OIL PRODUCTION CONTRIBUTION
# ==========================================

print("\n" + "=" * 50)
print("OIL PRODUCTION CONTRIBUTION BY WELL")
print("=" * 50)

# Calculate each well's percentage of total oil production
well_production["OIL_SHARE_PERCENT"] = (
    well_production["BORE_OIL_VOL"]
    / well_production["BORE_OIL_VOL"].sum()
) * 100

# Display oil production and contribution percentage
print(
    well_production[
        ["BORE_OIL_VOL", "OIL_SHARE_PERCENT"]
    ].round(2)
)

# Identify the highest oil-producing well
top_well = well_production["BORE_OIL_VOL"].idxmax()

print("\nHighest oil-producing well:", top_well)

# Identify the well with the lowest oil production
lowest_well = well_production["BORE_OIL_VOL"].idxmin()

print("Lowest oil-producing well:", lowest_well)

# ==========================================
# 4. INVESTIGATE F-4 AH INJECTION RECORDS
# ==========================================

print("\n" + "=" * 50)
print("INVESTIGATION OF F-4 AH INJECTION RECORDS")
print("=" * 50)

# Filter records for this well
well_4 = df[df["WELL_BORE_CODE"] == "NO 15/9-F-4 AH"]

print("\nTotal records for this well:")
print(len(well_4))

print("\nRecords by flow type:")
print(well_4["FLOW_KIND"].value_counts())

print("\nTotal oil production:")
print(well_4["BORE_OIL_VOL"].sum())

print("\nTotal gas production:")
print(well_4["BORE_GAS_VOL"].sum())

print("\nTotal water production:")
print(well_4["BORE_WAT_VOL"].sum())

print("\nWell type classification:")
print(well_4["WELL_TYPE"].value_counts())

# ==========================================
# 5. ANNUAL OIL PRODUCTION TREND
# ==========================================

print("\n" + "=" * 50)
print("ANNUAL OIL PRODUCTION TREND")
print("=" * 50)

# Extract year from the production date
production_data["YEAR"] = production_data["DATEPRD"].dt.year

# Calculate total oil production for each year
annual_oil = production_data.groupby("YEAR")["BORE_OIL_VOL"].sum()

print("\nAnnual oil production:")
print(annual_oil)

# Identify the year with the highest oil production
highest_year = annual_oil.idxmax()

print("\nYear with highest oil production:", highest_year)
print("Oil production in that year:", annual_oil.max())

# Identify the year with the lowest oil production
lowest_year = annual_oil.idxmin()

print("\nYear with lowest oil production:", lowest_year)
print("Oil production in that year:", annual_oil.min())

# ==========================================
# 6. CHECK ANNUAL DATA COVERAGE
# ==========================================

print("\n" + "=" * 50)
print("ANNUAL DATA COVERAGE")
print("=" * 50)

annual_coverage = production_data.groupby("YEAR").agg(
    RECORDS=("DATEPRD", "count"),
    FIRST_DATE=("DATEPRD", "min"),
    LAST_DATE=("DATEPRD", "max"),
    UNIQUE_DAYS=("DATEPRD", "nunique")
)

print("\nAnnual data coverage:")
print(annual_coverage)

# ==========================================
# 7. VISUALIZE ANNUAL OIL PRODUCTION
# ==========================================

# Calculate annual oil production
annual_oil_production = production_data.groupby("YEAR")["BORE_OIL_VOL"].sum()

# Create the bar chart
annual_oil_production.plot(kind="bar", figsize=(10, 6))

plt.title("Annual Oil Production")
plt.xlabel("Year")
plt.ylabel("Total Oil Production")
plt.xticks(rotation=45)
plt.grid(axis="y")
plt.tight_layout()

# Display the chart
plt.savefig("charts/annual_oil_production.png", dpi=300)
plt.close()

print("\nGraph saved successfully!")


# ==========================================
# 8. VISUALIZE OIL PRODUCTION BY WELL
# ==========================================

# Calculate total oil production for each producing well
well_oil_production = production_data.groupby(
    "WELL_BORE_CODE"
)["BORE_OIL_VOL"].sum().sort_values()

# Create a horizontal bar chart
well_oil_production.plot(
    kind="barh",
    figsize=(10, 6)
)

plt.title("Total Oil Production by Well")
plt.xlabel("Total Oil Production")
plt.ylabel("Well Name")
plt.grid(axis="x")
plt.tight_layout()

# Save the graph
plt.savefig("charts/oil_production_by_well.png", dpi=300)
plt.close()

print("\nOil production by well graph saved successfully!")


# ==========================================
# 9. MONTHLY OIL PRODUCTION TREND
# ==========================================

print("\n" + "=" * 50)
print("MONTHLY OIL PRODUCTION TREND")
print("=" * 50)

# Calculate total oil production for each month
monthly_oil_production = production_data.groupby(
    production_data["DATEPRD"].dt.to_period("M")
)["BORE_OIL_VOL"].sum()

# Convert monthly periods to dates for plotting
monthly_oil_production.index = monthly_oil_production.index.to_timestamp()

print("\nFirst 12 months of oil production:")
print(monthly_oil_production.head(12))
# Identify the highest and lowest production months
highest_month = monthly_oil_production.idxmax()
lowest_month = monthly_oil_production.idxmin()

print("\nHighest monthly oil production:")
print("Month:", highest_month.strftime("%B %Y"))
print("Volume:", round(monthly_oil_production.max(), 2))

print("\nLowest monthly oil production:")
print("Month:", lowest_month.strftime("%B %Y"))
print("Volume:", round(monthly_oil_production.min(), 2))

# Create the monthly trend chart
monthly_oil_production.plot(
    kind="line",
    figsize=(12, 6),
    marker="o",
    markersize=3
)

plt.title("Monthly Oil Production Trend")
plt.xlabel("Month")
plt.ylabel("Total Oil Production")
plt.grid(True)
plt.tight_layout()

# Save the graph
plt.savefig("charts/monthly_oil_production.png", dpi=300)
plt.close()

print("\nMonthly oil production graph saved successfully!")


# ==========================================
# 10. INVESTIGATE LOW PRODUCTION IN SEPTEMBER 2012
# ==========================================

print("\n" + "=" * 50)
print("SEPTEMBER 2012 PRODUCTION INVESTIGATION")
print("=" * 50)

# Filter production records for September 2012
september_2012 = production_data[
    (production_data["DATEPRD"].dt.year == 2012) &
    (production_data["DATEPRD"].dt.month == 9)
]

print("\nNumber of production records:")
print(len(september_2012))

print("\nNumber of unique production dates:")
print(september_2012["DATEPRD"].nunique())

print("\nFirst recorded date:")
print(september_2012["DATEPRD"].min())

print("\nLast recorded date:")
print(september_2012["DATEPRD"].max())

print("\nOil production by well in September 2012:")
print(
    september_2012.groupby("WELL_BORE_CODE")["BORE_OIL_VOL"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTotal oil production for September 2012:")
print(round(september_2012["BORE_OIL_VOL"].sum(), 2))

# ==========================================
# INVESTIGATE ALL WELLS IN SEPTEMBER 2012
# ==========================================

print("\n" + "=" * 50)
print("SEPTEMBER 2012: WELL-BY-WELL INVESTIGATION")
print("=" * 50)

september_2012 = production_data[
    (production_data["DATEPRD"].dt.year == 2012) &
    (production_data["DATEPRD"].dt.month == 9)
]

september_well_summary = september_2012.groupby(
    "WELL_BORE_CODE"
).agg(
    RECORDS=("DATEPRD", "count"),
    UNIQUE_DAYS=("DATEPRD", "nunique"),
    TOTAL_OPERATING_HOURS=("ON_STREAM_HRS", "sum"),
    TOTAL_OIL=("BORE_OIL_VOL", "sum")
)

print("\nSeptember 2012 summary by well:")
print(september_well_summary)

# ==========================================
# CHECK ALL FLOW TYPES IN SEPTEMBER 2012
# ==========================================

print("\n" + "=" * 50)
print("ALL WELL RECORDS: SEPTEMBER 2012")
print("=" * 50)

september_all = df[
    (df["DATEPRD"].dt.year == 2012) &
    (df["DATEPRD"].dt.month == 9)
]

september_all_summary = september_all.groupby(
    ["WELL_BORE_CODE", "FLOW_KIND"]
).agg(
    RECORDS=("DATEPRD", "count"),
    UNIQUE_DAYS=("DATEPRD", "nunique"),
    OPERATING_HOURS=("ON_STREAM_HRS", "sum"),
    OIL=("BORE_OIL_VOL", "sum"),
    GAS=("BORE_GAS_VOL", "sum"),
    WATER=("BORE_WAT_VOL", "sum")
)

print("\nAll well records by flow type:")
print(september_all_summary)

# ==========================================
# COMPARE PRODUCTION: AUGUST-OCTOBER 2012
# ==========================================

print("\n" + "=" * 50)
print("WELL PRODUCTION: AUGUST TO OCTOBER 2012")
print("=" * 50)

comparison_data = production_data[
    (production_data["DATEPRD"] >= "2012-08-01") &
    (production_data["DATEPRD"] <= "2012-10-31")
]

comparison_summary = comparison_data.groupby(
    ["WELL_BORE_CODE", comparison_data["DATEPRD"].dt.month]
).agg(
    RECORDS=("DATEPRD", "count"),
    OIL=("BORE_OIL_VOL", "sum")
)

print("\nProduction by well and month:")
print(comparison_summary)

# ==========================================
# 11. OPERATING HOURS AND OIL PRODUCTION RATE
# ==========================================

print("\n" + "=" * 50)
print("OPERATING HOURS AND OIL PRODUCTION RATE")
print("=" * 50)

# Filter records from August to October 2012
period_data = production_data[
    (production_data["DATEPRD"] >= "2012-08-01") &
    (production_data["DATEPRD"] <= "2012-10-31")
].copy()

# Create a month column
period_data["MONTH"] = period_data["DATEPRD"].dt.month

# Summarize each well by month
monthly_well_performance = period_data.groupby(
    ["WELL_BORE_CODE", "MONTH"]
).agg(
    RECORDS=("DATEPRD", "count"),
    OPERATING_HOURS=("ON_STREAM_HRS", "sum"),
    OIL_PRODUCTION=("BORE_OIL_VOL", "sum")
)
# Check for monthly records with zero operating hours
print("\nMonthly well summaries with zero operating hours:")
print(
    monthly_well_performance[
        monthly_well_performance["OPERATING_HOURS"] == 0
    ]
)
# Exclude zero operating hours from the rate calculation
operating_hours = monthly_well_performance["OPERATING_HOURS"].mask(
    monthly_well_performance["OPERATING_HOURS"] == 0
)

# Calculate oil production per operating hour
monthly_well_performance["OIL_PER_OPERATING_HOUR"] = (
    monthly_well_performance["OIL_PRODUCTION"] / operating_hours
)

print("\nMonthly operating hours and oil production:")
print(monthly_well_performance.round(2))

# ==========================================
# 12. MONTHLY OIL PRODUCTION RATE BY WELL
# ==========================================


print("\n" + "=" * 50)
print("MONTHLY OIL PRODUCTION RATE BY WELL")
print("=" * 50)

# Create a monthly date column
production_data["MONTH"] = production_data["DATEPRD"].dt.to_period("M")

# Group records by well and month
monthly_rate = production_data.groupby(
    ["WELL_BORE_CODE", "MONTH"]
).agg(
    TOTAL_OIL=("BORE_OIL_VOL", "sum"),
    TOTAL_OPERATING_HOURS=("ON_STREAM_HRS", "sum"),
    RECORDS=("DATEPRD", "count")
)

# Exclude zero operating hours from the rate calculation
operating_hours = monthly_rate["TOTAL_OPERATING_HOURS"].mask(
    monthly_rate["TOTAL_OPERATING_HOURS"] == 0
)

# Calculate oil production per operating hour
monthly_rate["OIL_PER_OPERATING_HOUR"] = (
    monthly_rate["TOTAL_OIL"] / operating_hours
)

# Display first 20 results
print("\nMonthly production rates for all wells:")
print(monthly_rate.head(20).round(2))

# Identify highest valid rate
valid_rates = monthly_rate.dropna(
    subset=["OIL_PER_OPERATING_HOUR"]
)

highest_rate = valid_rates["OIL_PER_OPERATING_HOUR"].idxmax()

print("\nHighest monthly production rate:")
print("Well:", highest_rate[0])
print("Month:", highest_rate[1])
print("Rate:", round(valid_rates.loc[highest_rate, "OIL_PER_OPERATING_HOUR"], 2))

# Identify lowest valid rate
lowest_rate = valid_rates["OIL_PER_OPERATING_HOUR"].idxmin()

print("\nLowest monthly production rate:")
print("Well:", lowest_rate[0])
print("Month:", lowest_rate[1])
print("Rate:", round(valid_rates.loc[lowest_rate, "OIL_PER_OPERATING_HOUR"], 2))

# ==========================================
# 13. MONTHLY OIL PRODUCTION RATE TREND BY WELL
# ==========================================

print("\n" + "=" * 50)
print("MONTHLY OIL PRODUCTION RATE TREND BY WELL")
print("=" * 50)

# Convert the monthly data into a format suitable for plotting
rate_data = monthly_rate.reset_index()

# Convert monthly periods to dates
rate_data["MONTH"] = rate_data["MONTH"].dt.to_timestamp()

# Create the line chart
plt.figure(figsize=(14, 7))

for well in rate_data["WELL_BORE_CODE"].unique():

    well_data = rate_data[
        rate_data["WELL_BORE_CODE"] == well
    ]

    plt.plot(
        well_data["MONTH"],
        well_data["OIL_PER_OPERATING_HOUR"],
        marker="o",
        markersize=3,
        label=well
    )

# Chart formatting
plt.title("Monthly Oil Production Rate by Well", fontsize=16)
plt.xlabel("Month", fontsize=12)
plt.ylabel("Oil Volume per Operating Hour", fontsize=12)

plt.legend(title="Well", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)

plt.tight_layout()

# Save the chart
plt.savefig("charts/Monthly Oil Production Rate by Well.png", dpi=300)

# Display the chart
plt.show()

# ==========================================
# 14. PEAK PRODUCTION ANALYSIS: TOP TWO WELLS
# ==========================================

print("\n" + "=" * 50)
print("PEAK PRODUCTION ANALYSIS: TOP TWO WELLS")
print("=" * 50)

# Select the two largest oil-producing wells
major_wells = ["NO 15/9-F-12 H", "NO 15/9-F-14 H"]

# Calculate monthly oil production for each well
major_well_data = production_data[
    production_data["WELL_BORE_CODE"].isin(major_wells)
].groupby(
    ["WELL_BORE_CODE", "MONTH"]
).agg(
    MONTHLY_OIL=("BORE_OIL_VOL", "sum")
).reset_index()

# Display the monthly production data
print("\nMonthly oil production for the two major wells:")
print(major_well_data.head(20).to_string(index=False, formatters={
    "MONTHLY_OIL": "{:.2f}".format
}))

# Identify the peak production month for each well
for well in major_wells:

    well_data = major_well_data[
        major_well_data["WELL_BORE_CODE"] == well
    ]

    peak_index = well_data["MONTHLY_OIL"].idxmax()
    peak_record = well_data.loc[peak_index]

    print("\nWell:", well)
    print("Peak production month:", peak_record["MONTH"])
    print("Peak monthly oil production:", round(peak_record["MONTHLY_OIL"], 2))


# ==========================================
# 15. MONTHLY OIL PRODUCTION TREND: TOP TWO WELLS
# ==========================================

print("\n" + "=" * 50)
print("MONTHLY OIL PRODUCTION TREND: TOP TWO WELLS")
print("=" * 50)

# Convert monthly periods to dates for plotting
major_well_data["MONTH"] = major_well_data["MONTH"].dt.to_timestamp()

# Create the chart
plt.figure(figsize=(14, 7))

# Plot each major producing well
for well in major_well_data["WELL_BORE_CODE"].unique():

    well_data = major_well_data[
        major_well_data["WELL_BORE_CODE"] == well
    ]

    plt.plot(
        well_data["MONTH"],
        well_data["MONTHLY_OIL"],
        marker="o",
        markersize=3,
        label=well
    )

# Format the chart
plt.title("Monthly Oil Production Trend: Top Two Wells", fontsize=16)
plt.xlabel("Month", fontsize=12)
plt.ylabel("Monthly Oil Production", fontsize=12)

plt.legend(title="Well")
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)

plt.tight_layout()

# Display the chart
# Save the chart
plt.savefig("charts/monthly oil production trend top two wells.png", dpi=300)

# Display the chart
plt.show()


# ==========================================
# 16. PEAK-TO-LATEST POSITIVE PRODUCTION COMPARISON
# ==========================================

print("\n" + "=" * 50)
print("PEAK-TO-LATEST POSITIVE PRODUCTION COMPARISON")
print("=" * 50)

for well in major_well_data["WELL_BORE_CODE"].unique():

    well_data = major_well_data[
        major_well_data["WELL_BORE_CODE"] == well
    ].copy()

    # Identify the peak production month
    peak_row = well_data.loc[
        well_data["MONTHLY_OIL"].idxmax()
    ]

    # Keep only months with positive oil production
    positive_production = well_data[
        well_data["MONTHLY_OIL"] > 0
    ]

    # Identify the latest month with positive production
    latest_row = positive_production.sort_values(
        "MONTH"
    ).iloc[-1]

    peak_production = peak_row["MONTHLY_OIL"]
    latest_production = latest_row["MONTHLY_OIL"]

    # Calculate percentage change from peak
    percentage_change = (
        (latest_production - peak_production)
        / peak_production
    ) * 100

    print(f"\nWell: {well}")
    print(f"Peak production month: {peak_row['MONTH']}")
    print(f"Peak monthly production: {peak_production:.2f}")
    print(f"Latest positive production month: {latest_row['MONTH']}")
    print(f"Latest positive monthly production: {latest_production:.2f}")
    print(f"Change from peak: {percentage_change:.2f}%")


# ==========================================
# 17. ZERO-PRODUCTION MONTHS BY WELL
# ==========================================

print("\n" + "=" * 50)
print("ZERO-PRODUCTION MONTHS BY WELL")
print("=" * 50)

# Filter production records only
production_data = df[df["FLOW_KIND"] == "production"].copy()

# Create monthly dates
production_data["MONTH"] = production_data["DATEPRD"].dt.to_period("M")

# Calculate total monthly oil production by well
monthly_well_production = production_data.groupby(
    ["WELL_BORE_CODE", "MONTH"]
)["BORE_OIL_VOL"].sum().reset_index()

# Count zero-production and positive-production months
monthly_well_production["ZERO_PRODUCTION"] = (
    monthly_well_production["BORE_OIL_VOL"] == 0
)

monthly_well_production["POSITIVE_PRODUCTION"] = (
    monthly_well_production["BORE_OIL_VOL"] > 0
)

# Summarise by well
zero_production_summary = monthly_well_production.groupby(
    "WELL_BORE_CODE"
).agg(
    TOTAL_MONTHS=("MONTH", "count"),
    ZERO_PRODUCTION_MONTHS=("ZERO_PRODUCTION", "sum"),
    POSITIVE_PRODUCTION_MONTHS=("POSITIVE_PRODUCTION", "sum")
)

# Calculate percentage of zero-production months
zero_production_summary["ZERO_MONTH_PERCENT"] = (
    zero_production_summary["ZERO_PRODUCTION_MONTHS"]
    / zero_production_summary["TOTAL_MONTHS"]
) * 100

# Sort by most zero-production months
zero_production_summary = zero_production_summary.sort_values(
    "ZERO_PRODUCTION_MONTHS",
    ascending=False
)

print("\nZero-production summary by well:")
print(zero_production_summary.round(2).to_string())

# ==========================================
# 18. INVESTIGATE ZERO-PRODUCTION MONTHS
# ==========================================

print("\n" + "=" * 50)
print("INVESTIGATION OF ZERO-PRODUCTION MONTHS")
print("=" * 50)

# Select months with zero recorded oil production
zero_months = monthly_well_production[
    monthly_well_production["BORE_OIL_VOL"] == 0
].copy()

# Sort by well and month
zero_months = zero_months.sort_values(
    ["WELL_BORE_CODE", "MONTH"]
)

print("\nExact zero-production months by well:")

for well, group in zero_months.groupby("WELL_BORE_CODE"):

    print("\nWell:", well)

    print(
        group[["MONTH", "BORE_OIL_VOL"]].to_string(index=False)
    )
# ==========================================
# 19. INVESTIGATE F-14 H ZERO-PRODUCTION PERIODS
# ==========================================

print("\n" + "=" * 50)
print("INVESTIGATION OF F-14 H ZERO-PRODUCTION PERIODS")
print("=" * 50)

# Select F-14 H production records
f14_data = df[
    (df["WELL_BORE_CODE"] == "NO 15/9-F-14 H")
    & (df["FLOW_KIND"] == "production")
].copy()

# Define the periods to investigate
periods = [
    ("2008-02-01", "2008-06-30"),
    ("2016-08-01", "2016-09-30")
]

for start_date, end_date in periods:

    period_data = f14_data[
        (f14_data["DATEPRD"] >= start_date)
        & (f14_data["DATEPRD"] <= end_date)
    ].copy()

    print(f"\nPeriod: {start_date} to {end_date}")

    print("Number of records:", len(period_data))

    print("Unique recorded dates:",
          period_data["DATEPRD"].nunique())

    print("Total operating hours:",
          period_data["ON_STREAM_HRS"].sum())

    print("Total oil production:",
          period_data["BORE_OIL_VOL"].sum())

    print("Total gas production:",
          period_data["BORE_GAS_VOL"].sum())

    print("Total water production:",
          period_data["BORE_WAT_VOL"].sum())

    print("\nDaily records:")

    print(
        period_data[
            [
                "DATEPRD",
                "ON_STREAM_HRS",
                "BORE_OIL_VOL",
                "BORE_GAS_VOL",
                "BORE_WAT_VOL"
            ]
        ].to_string(index=False)
    )
# ==========================================
# 20. F-14 H: PRODUCTION BEFORE AND AFTER ZERO PERIODS
# ==========================================

print("\n" + "=" * 50)
print("F-14 H: PRODUCTION BEFORE AND AFTER ZERO PERIODS")
print("=" * 50)

# Group F-14 H production records by month
f14_monthly = f14_data.copy()

f14_monthly["MONTH"] = f14_monthly["DATEPRD"].dt.to_period("M")

f14_monthly_summary = f14_monthly.groupby("MONTH").agg(
    RECORDS=("DATEPRD", "count"),
    OPERATING_HOURS=("ON_STREAM_HRS", "sum"),
    OIL=("BORE_OIL_VOL", "sum"),
    GAS=("BORE_GAS_VOL", "sum"),
    WATER=("BORE_WAT_VOL", "sum")
)

# Examine the transition around 2008
print("\n2008: Production transition")

print(
    f14_monthly_summary.loc["2008-02":"2008-08"].round(2).to_string()
)

# Examine the transition around 2016
print("\n2016: Production transition")

print(
    f14_monthly_summary.loc["2016-05":"2016-09"].round(2).to_string()
)
# Check the effect of negative water production records
negative_water = production_data[
    production_data["BORE_WAT_VOL"] < 0
]

print("\nRecords with negative water production:")
print(
    negative_water[
        ["DATEPRD", "WELL_BORE_CODE", "BORE_WAT_VOL"]
    ]
)
# Sensitivity check: compare water ratios with negative values
# retained and with negative values treated as zero

sensitivity_data = production_data.copy()

sensitivity_data["BORE_WAT_VOL_NONNEGATIVE"] = (
    sensitivity_data["BORE_WAT_VOL"].clip(lower=0)
)

sensitivity_summary = sensitivity_data.groupby(
    "WELL_BORE_CODE"
).agg(
    TOTAL_OIL=("BORE_OIL_VOL", "sum"),
    ORIGINAL_WATER=("BORE_WAT_VOL", "sum"),
    NONNEGATIVE_WATER=("BORE_WAT_VOL_NONNEGATIVE", "sum")
)

sensitivity_summary["ORIGINAL_WOR"] = (
    sensitivity_summary["ORIGINAL_WATER"]
    / sensitivity_summary["TOTAL_OIL"]
)

sensitivity_summary["ADJUSTED_WOR"] = (
    sensitivity_summary["NONNEGATIVE_WATER"]
    / sensitivity_summary["TOTAL_OIL"]
)

sensitivity_summary["ORIGINAL_WATER_CUT"] = (
    sensitivity_summary["ORIGINAL_WATER"]
    / (
        sensitivity_summary["ORIGINAL_WATER"]
        + sensitivity_summary["TOTAL_OIL"]
    )
) * 100

sensitivity_summary["ADJUSTED_WATER_CUT"] = (
    sensitivity_summary["NONNEGATIVE_WATER"]
    / (
        sensitivity_summary["NONNEGATIVE_WATER"]
        + sensitivity_summary["TOTAL_OIL"]
    )
) * 100

print("\nSensitivity Check: Effect of Negative Water Values")
print(sensitivity_summary.round(3).to_string())

# ==========================================
# PREPARE WATER DATA FOR RATIO ANALYSIS
# ==========================================

# Create a separate copy for water analysis
water_analysis_data = production_data.copy()

# Treat negative water measurements as zero for ratio calculations
water_analysis_data["BORE_WAT_VOL_ANALYSIS"] = (
    water_analysis_data["BORE_WAT_VOL"].clip(lower=0)
)
# Check monthly water cut impact of negative water values

monthly_sensitivity = production_data.copy()

monthly_sensitivity["MONTH"] = (
    monthly_sensitivity["DATEPRD"].dt.to_period("M")
)

monthly_sensitivity["NONNEGATIVE_WATER"] = (
    monthly_sensitivity["BORE_WAT_VOL"].clip(lower=0)
)

monthly_sensitivity_summary = monthly_sensitivity.groupby(
    ["WELL_BORE_CODE", "MONTH"]
).agg(
    MONTHLY_OIL=("BORE_OIL_VOL", "sum"),
    ORIGINAL_WATER=("BORE_WAT_VOL", "sum"),
    NONNEGATIVE_WATER=("NONNEGATIVE_WATER", "sum")
).reset_index()

monthly_sensitivity_summary["ORIGINAL_WATER_CUT"] = (
    monthly_sensitivity_summary["ORIGINAL_WATER"]
    / (
        monthly_sensitivity_summary["MONTHLY_OIL"]
        + monthly_sensitivity_summary["ORIGINAL_WATER"]
    )
) * 100

monthly_sensitivity_summary["ADJUSTED_WATER_CUT"] = (
    monthly_sensitivity_summary["NONNEGATIVE_WATER"]
    / (
        monthly_sensitivity_summary["MONTHLY_OIL"]
        + monthly_sensitivity_summary["NONNEGATIVE_WATER"]
    )
) * 100

affected_months = monthly_sensitivity_summary[
    monthly_sensitivity_summary["ORIGINAL_WATER"]
    != monthly_sensitivity_summary["NONNEGATIVE_WATER"]
]

print("\nMonthly Water Cut Sensitivity for Records With Negative Water")

print(
    affected_months.to_string(
        index=False,
        formatters={
            "MONTHLY_OIL": "{:.2f}".format,
            "ORIGINAL_WATER": "{:.2f}".format,
            "NONNEGATIVE_WATER": "{:.2f}".format,
            "ORIGINAL_WATER_CUT": "{:.3f}".format,
            "ADJUSTED_WATER_CUT": "{:.3f}".format
        }
    )
)
# Prepare production data for water ratio calculations
# Retain original production data and prevent negative water
# volumes from affecting derived water ratios

water_ratio_data = production_data.copy()

water_ratio_data["BORE_WAT_VOL"] = (
    water_ratio_data["BORE_WAT_VOL"].clip(lower=0)
)
# ==========================================
# 21. WATER-TO-OIL RATIO (WOR) ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("WATER-TO-OIL RATIO ANALYSIS")
print("=" * 50)

# Calculate total oil and adjusted water production by well
water_oil_summary = water_analysis_data.groupby(
    "WELL_BORE_CODE"
).agg(
    TOTAL_OIL=("BORE_OIL_VOL", "sum"),
    TOTAL_WATER=("BORE_WAT_VOL_ANALYSIS", "sum")
)

# Calculate Water-to-Oil Ratio
water_oil_summary["WATER_TO_OIL_RATIO"] = (
    water_oil_summary["TOTAL_WATER"]
    / water_oil_summary["TOTAL_OIL"]
)

# Sort wells by water-to-oil ratio
water_oil_summary = water_oil_summary.sort_values(
    "WATER_TO_OIL_RATIO",
    ascending=False
)

print("\nWater-to-Oil Ratio by Well:")
print(water_oil_summary.round(3).to_string())


# ==========================================
# 22. WATER CUT ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("WATER CUT ANALYSIS BY WELL")
print("=" * 50)

# Calculate water cut percentage
water_oil_summary["WATER_CUT_PERCENT"] = (
    water_oil_summary["TOTAL_WATER"]
    / (
        water_oil_summary["TOTAL_WATER"]
        + water_oil_summary["TOTAL_OIL"]
    )
) * 100

# Sort wells by water cut
water_oil_summary = water_oil_summary.sort_values(
    "WATER_CUT_PERCENT",
    ascending=False
)

print("\nWater Cut by Well:")
print(
    water_oil_summary[
        ["TOTAL_OIL", "TOTAL_WATER", "WATER_TO_OIL_RATIO",
         "WATER_CUT_PERCENT"]
    ].round(2).to_string()
)


# ==========================================
# 23. MONTHLY WATER CUT TREND
# ==========================================

print("\n" + "=" * 50)
print("MONTHLY WATER CUT TREND: MAJOR WELLS")
print("=" * 50)

# Create a working copy
monthly_water_data = water_analysis_data.copy()

# Create monthly date column
monthly_water_data["MONTH"] = (
    monthly_water_data["DATEPRD"].dt.to_period("M")
)

# Calculate monthly oil and adjusted water volumes by well
monthly_water_summary = monthly_water_data.groupby(
    ["WELL_BORE_CODE", "MONTH"]
).agg(
    MONTHLY_OIL=("BORE_OIL_VOL", "sum"),
    MONTHLY_WATER=("BORE_WAT_VOL_ANALYSIS", "sum")
).reset_index()

# Calculate monthly water cut
monthly_water_summary["WATER_CUT_PERCENT"] = (
    monthly_water_summary["MONTHLY_WATER"]
    / (
        monthly_water_summary["MONTHLY_OIL"]
        + monthly_water_summary["MONTHLY_WATER"]
    )
) * 100

# Select the two major wells
major_wells = [
    "NO 15/9-F-12 H",
    "NO 15/9-F-14 H"
]

major_water_data = monthly_water_summary[
    monthly_water_summary["WELL_BORE_CODE"].isin(major_wells)
].copy()
# Investigate missing months and undefined water cut

for well in major_wells:

    well_data = major_water_data[
        major_water_data["WELL_BORE_CODE"] == well
    ].sort_values("MONTH")

    print(f"\nMonthly coverage investigation: {well}")

    # Identify months with undefined water cut
    undefined_months = well_data[
        well_data["WATER_CUT_PERCENT"].isna()
    ]

    print("\nMonths with undefined water cut:")
    print(undefined_months.to_string(index=False))

    # Identify months with no records in the monthly summary
    all_months = pd.period_range(
        start=well_data["MONTH"].min(),
        end=well_data["MONTH"].max(),
        freq="M"
    )

    missing_months = all_months.difference(
        well_data["MONTH"]
    )

    print("\nMonths missing from the monthly summary:")
    print(list(missing_months))

# Display recent records
print("\nRecent monthly water cut:")
print(
    major_water_data.groupby(
    "WELL_BORE_CODE", group_keys=False
).tail(10).to_string(
        index=False,
        formatters={
            "MONTHLY_OIL": "{:.2f}".format,
            "MONTHLY_WATER": "{:.2f}".format,
            "WATER_CUT_PERCENT": "{:.2f}".format
        }
    )
)

# Plot monthly water cut
plt.figure(figsize=(14, 7))

for well in major_wells:

    well_data = major_water_data[
        major_water_data["WELL_BORE_CODE"] == well
    ].sort_values("MONTH")

    # Convert monthly periods to actual dates
    plot_dates = well_data["MONTH"].dt.to_timestamp()

    plt.plot(
        plot_dates,
        well_data["WATER_CUT_PERCENT"],
        label=well
    )

plt.title("Monthly Water Cut Trend: F-12 H and F-14 H")
plt.xlabel("Year")
plt.ylabel("Water Cut (%)")
plt.legend(title="Well")
plt.grid(True, alpha=0.3)

# Display one date label per year
ax = plt.gca()
ax.xaxis.set_major_locator(mdates.YearLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

plt.tight_layout()

# Save the chart
plt.savefig("charts/monthly water cut trends f-12H and f-14H.png", dpi=300)

# Display the chart
plt.show()
