# Oil and Gas Production Data Cleaning, Validation and Exploratory Analysis

## Project Overview

This project uses Python to clean, validate and analyse oil and gas production data. It combines data quality investigation with exploratory data analysis to examine production performance across multiple wells.

The project uses the Volve production dataset, which contains daily production records from multiple wells. The dataset was examined to identify missing values, unusual measurements, inconsistent records and other data quality issues that could affect further analysis.

Rather than automatically deleting records or replacing missing values, the project uses data quality checks, investigation and flagging to preserve the original measurements and document issues that require further review.

## Dataset Description

The project uses the Volve field production dataset, which contains daily production and operational records from multiple wells.

The dataset contains 15,634 records and 24 original columns. It covers the period from September 2007 to December 2016.

Key variables include:

- `DATEPRD`: Production date.
- `WELL_BORE_CODE`: Well identification code.
- `ON_STREAM_HRS`: Number of hours recorded as on-stream for the well.
- `BORE_OIL_VOL`: Daily oil production volume.
- `BORE_GAS_VOL`: Daily gas production volume.
- `BORE_WAT_VOL`: Daily water production volume.
- `BORE_WI_VOL`: Water injection volume.
- `FLOW_KIND`: Type of flow, such as production or injection.
- `WELL_TYPE`: Well classification.

The original Excel workbook contains separate sheets for daily and monthly production data. This project focuses on the Daily Production Data sheet.


## Tools and Technologies

The following tools and Python libraries were used in this project:

- **Python:** Main programming language used to perform data checks and validation.
- **Pandas:** Used to load, examine, manipulate and analyse the production dataset.
- **Matplotlib:** Used to create charts and visualise oil production and water cut trends.
- **NumPy:** Used for numerical operations and validation of exported data.
- **openpyxl:** Used to read and write Excel workbooks.
- **Visual Studio Code:** Development environment used to write and execute the Python scripts.
- **Microsoft Excel:** Used to inspect the source dataset and review exported results.
- **Power BI Desktop:** Used to build an interactive dashboard for production performance analysis and visualisation.


## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/ihuomavictory/oil-and-gas-production-data-analysis.git
```

### 2. Open the project folder

```bash
cd oil-and-gas-production-data-analysis
```

### 3. Install the required libraries

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Python scripts

Run the initial data exploration and cleaning script:

```bash
python notebooks/01_initial_data_exploration.py
```

Then run the exploratory data analysis script:

```bash
python notebooks/02_exploratory_data_analysis.py
```

The scripts use the original Volve production dataset included in the project repository.

## Project Structure

```text
BI ANALYSIS PROJECT/
│
├── charts/
│   ├── annual_oil_production.png
│   ├── Monthly Oil Production Rate by Well.png
│   ├── monthly oil production trend top two wells.png
│   ├── monthly water cut trends f-12H and f-14H.png
│   ├── monthly_oil_production.png
│   └── oil_production_by_well.png
│
├── documentation/
│   ├── Automated_Data_Cleaning_Project_Study_Guide.docx
│   └── Automated_Data_Cleaning_Validation_Initial_Report.docx
│
├── notebooks/
│   ├── 01_initial_data_exploration.py
│   └── 02_exploratory_data_analysis.py
│
├── old_chart_versions/
│   ├── MOP R BY WELL.png
│   ├── MOP T TOP TWO WELLS.png
│   └── MWCT F-12 H and F-14 H.png
│
├── powerbi/
│   └── Volve_Production_Performance_Dashboard.pbix
│
├── reports/
│   ├── EDA_Findings_Report.docx
│   ├── EDA_Findings_Report.md
│   ├── EDA_Findings_Report.pdf
│   └── Volve_Production_Performance_Dashboard.pdf
│
├── cleaned_production_data.xlsx
├── data_quality_review.xlsx
├── Volve production data.xlsx
├── .gitignore
├── DATA_SOURCE.md
├── powerbi_dashboard_overview.png
├── powerbi_dashboard_trends.png
├── requirements.txt
└── README.md
```
## Data Quality Checks and Investigation

The dataset was examined using a series of automated checks to identify records and patterns that could affect the reliability of further analysis.

The checks covered the following areas:

1. **Missing values:** Examined missing data across production, injection and operational measurement columns. Missing values were also compared across wells and flow types to identify patterns.

2. **Duplicate records:** Checked for exact duplicate rows and repeated well-date combinations.

3. **Invalid measurements:** Checked production and injection volumes for negative values and examined measurements outside expected ranges.

4. **Operational anomalies:** Investigated operating hours above 24, records with zero operating hours but positive production, and records with operating hours but no production.

5. **Data consistency:** Compared well classifications and flow types, checked well identifiers and examined field and facility mappings.

6. **Sensor data availability:** Examined missing pressure, temperature and other sensor measurements, including periods of missing annulus pressure data.

7. **Outlier investigation:** Used the Interquartile Range (IQR) method to identify unusual production volumes. Results were examined by individual well rather than relying only on overall dataset limits.

8. **Production rate analysis:** Calculated oil and gas production rates using operating hours to investigate unusual daily production values.

The investigation also examined patterns across wells and dates to distinguish possible data quality issues from unusual but potentially valid operational conditions.

## Key Findings

The data quality investigation identified several issues and unusual patterns:

- **Missing data:** Missing values were concentrated in specific operational and sensor measurement columns. Some missing values were structural, such as production volumes being unavailable for injection records.

- **Negative production values:** Four records contained negative water production volumes. No negative oil or gas production values were found.

- **Operating hours:** Twenty records had operating hours above 24. Three records showed positive production despite recording zero operating hours.

- **Classification inconsistencies:** Eighteen records had differences between their FLOW_KIND and WELL_TYPE classifications.

- **Missing annulus pressure:** A total of 1,271 production records had missing annulus pressure measurements. These were concentrated in particular wells and periods.

- **Unusual production values:** The IQR method identified unusual production volumes. Further investigation showed that some flagged values represented sustained production patterns rather than isolated errors.

- **Date gaps:** Ninety-nine gaps in daily records were identified across four wells. These were documented for further consideration rather than automatically treated as errors.

The five consolidated quality flags recorded 1,316 flag occurrences across 1,312 unique records. The difference reflects records in which more than one data quality issue was identified.


## Cleaning Decisions and Treatment of Flagged Records

The data quality findings guided the cleaning decisions applied to the dataset. Values were not changed simply because they were missing, unusual or flagged during the investigation. Each issue was documented for review while preserving the original production records and measurements.

The following decisions were applied:

- **Original records preserved:** No rows were deleted during the cleaning process.
- **Missing values retained:** Missing measurements were not automatically replaced. This was important because some missing values were related to the type of operation or periods when measurements were unavailable.
- **Unusual values flagged:** Negative water production, operating hours above 24, positive production with zero operating hours, and classification mismatches were flagged for review.
- **Missing sensor measurements documented:** Records with missing annulus pressure and other sensor measurements were identified without assuming that the missing values were errors.
- **Outliers retained:** Unusual production values were investigated by well and retained because an unusual value does not necessarily indicate an incorrect measurement.
- **Data types preserved:** Existing data types were reviewed and retained where appropriate.
- **Data quality flags documented:** The identified issues and their corresponding flags were recorded in the data quality review workbook.

The process produced a cleaned working dataset containing the original 24 columns and seven additional data quality columns. These columns record the identified issues and the number of flags associated with each record.

No original production measurements were overwritten or imputed.

## Project Deliverables

The project produced two Excel workbooks:

### 1. Data Quality Review (`data_quality_review.xlsx`)

This workbook contains four sheets:

- **Quality Summary:** Overview of the identified data quality issues.
- **Flagged Records:** Records identified for further investigation.
- **All Records With Flags:** Complete dataset with the quality flags.
- **Flag Definitions:** Explanation of the flags used in the project.

### 2. Cleaned Production Data (`cleaned_production_data.xlsx`)

This workbook contains the original production dataset alongside seven additional data quality columns. These columns record identified issues and the number of flags associated with each record.

All 15,634 original records and production measurements were retained. No original measurements were overwritten or automatically imputed.

## Exploratory Data Analysis (EDA)

Following the data cleaning and validation process, exploratory data analysis was performed on the cleaned production dataset.

The analysis used Python, Pandas and Matplotlib to examine production performance across seven wells.

The EDA covered:

- Oil production contribution by well.
- Annual and monthly oil production trends.
- Monthly oil production rates based on operating hours.
- Zero-production periods and their relationship with operating hours.
- Water-to-oil ratio and cumulative water cut.
- Monthly water cut trends for the two largest producing wells.


## Key EDA Findings

- Total recorded oil production was 10,037,080.61 Sm³.
- F-12 H and F-14 H contributed a combined 84.91% of total recorded oil production.
- 2009 recorded the highest annual oil production, with 2,684,392.04 Sm³.
- December 2008 recorded the highest monthly oil production, with 276,638.95 Sm³.
- Some zero-production periods coincided with zero recorded operating hours.
- F-14 H recorded a cumulative water cut of 64.37%.

The analysis also produced six visualisations covering well-level production contribution, annual production, monthly production, production rates and monthly water cut trends.


## EDA Deliverables

The EDA outputs are organised as follows:

- `notebooks/01_initial_data_exploration.py`: Python script used for initial dataset inspection and data quality assessment.
- `notebooks/02_exploratory_data_analysis.py`: Python script used to analyse production performance and generate visualisations.
- `charts/`: Folder containing the generated visualisations.
- `reports/EDA_Findings_Report.md`: Markdown version of the findings report.
- `reports/EDA_Findings_Report.docx`: Editable Word report.
- `reports/EDA_Findings_Report.pdf`: PDF version of the report.

## EDA Visualisations

The following charts were generated using Python and Matplotlib.

#### 1. Annual Oil Production

![Annual Oil Production](charts/annual_oil_production.png)

#### 2. Oil Production by Well

![Oil Production by Well](charts/oil_production_by_well.png)

#### 3. Monthly Oil Production

![Monthly Oil Production](charts/monthly_oil_production.png)

#### 4. Monthly Oil Production Rate by Well

![Monthly Oil Production Rate by Well](charts/Monthly%20Oil%20Production%20Rate%20by%20Well.png)

#### 5. Monthly Oil Production Trend of the Top Two Wells

![Monthly Oil Production Trend](charts/monthly%20oil%20production%20trend%20top%20two%20wells.png)

#### 6. Monthly Water Cut Trends for F-12 H and F-14 H

![Monthly Water Cut Trends](charts/monthly%20water%20cut%20trends%20f-12H%20and%20f-14H.png)

## Power BI Dashboard

![Power BI Production Overview Dashboard](powerbi_dashboard_overview.png)

![Power BI Production Trends Dashboard](powerbi_dashboard_trends.png)

An interactive Power BI dashboard was developed to present the production analysis in a visual format.

The dashboard contains two pages:

### 1. Production Overview

This page presents:
- Total production records.
- Total oil production.
- Total gas production.
- Total water production.
- Oil production by well.
- Production and injection record distribution.
- A well slicer for filtering the visualisations.

### 2. Production Trends

This page presents:
- Monthly oil production trends.
- Monthly gas production trends.
- Monthly water production trends.
- A well slicer for examining production trends across individual wells.

The dashboard allows users to explore production performance across the seven wells and examine changes over time.

### Dashboard Deliverable

- [Download the Editable Power BI Dashboard (.pbix)](powerbi/Volve_Production_Performance_Dashboard.pbix)
- [View the Power BI Dashboard PDF](reports/Volve_Production_Performance_Dashboard.pdf)

## Final Validation

The exported cleaned dataset was compared with the original data to verify that the export process had not introduced unintended changes.

The final audit confirmed that:

- The original column names were preserved.
- The dataset dimensions were consistent.
- Original numerical values matched within a small floating-point tolerance.
- Dates, text values and quality flags matched.
- All 15,634 records were retained.
- A total of 1,312 records were identified for investigation.

**Final audit result: PASS.**

## Project Limitations

A few limitations should be considered when interpreting the results:

- Some missing measurements could not be confirmed as errors or equipment failures using the available dataset alone.
- Unusual production values require operational context before they can be classified as incorrect.
- Date gaps were identified but not assumed to represent missing production records.
- No automatic imputation or deletion was performed because there was insufficient evidence to justify changing the original measurements.
- The analysis is exploratory. Additional investigation using operational, reservoir and well history data would be needed to explain the causes behind the observed production trends.


## Conclusion

This project involved cleaning, validating and analysing oil and gas production data using Python, followed by the development of an interactive Power BI dashboard.

The work demonstrates the use of Python for data quality investigation, validation, exploratory analysis and visualisation. Original production measurements were preserved, while identified data quality issues were documented for further review. Power BI was used to present production performance through interactive charts, summary indicators and well-level filters.

The resulting dataset, analytical reports and dashboard provide a documented basis for examining production performance across the Volve field wells.