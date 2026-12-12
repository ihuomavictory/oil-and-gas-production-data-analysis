# Exploratory Data Analysis (EDA) Report

## Project Title
Oil and Gas Production Performance Analysis

## 1. Project Overview

This project examines historical oil and gas production data to understand production performance across multiple wells over time.

The analysis focuses on oil production trends, well-level performance, operating hours, zero-production periods, and water production patterns.

Python, particularly the Pandas and Matplotlib libraries, was used to clean, explore, analyse, and visualise the dataset.

## 2. Objectives of the Analysis

The main objectives are to:

- Examine the structure and quality of the production dataset.
- Compare oil production across individual wells.
- Identify production trends and changes over time.
- Investigate periods of zero recorded oil production.
- Examine operating hours and oil production rates.
- Analyse water-to-oil ratio and water cut.
- Identify findings that can support further investigation and reporting.

## 3. Dataset Description

The analysis was performed using the cleaned production dataset stored in `cleaned_production_data.xlsx`.

The dataset contains historical production and injection records from seven wells.

### 3.1 Dataset Profile

| Attribute | Description |
|---|---|
| Number of records | 15,634 |
| Number of columns | 31 |
| Number of wells | 7 |
| Start date | 1 September 2007 |
| End date | 1 December 2016 |
| Production records | 9,161 |
| Injection records | 6,473 |
| Production well type (OP) records | 9,143 |
| Injection well type (WI) records | 6,491 |

### 3.2 Wells Included

The dataset covers the following wells:

- F-1 C
- F-4 AH
- F-5 AH
- F-11 H
- F-12 H
- F-14 H
- F-15 D

F-4 AH has 3,327 records, all classified as injection records. No oil, gas, or water production was recorded for this well in the dataset.

### 3.3 Data Coverage

The records cover approximately nine years of historical activity, from September 2007 to December 2016.

The dataset includes both production and injection activities. This distinction was important during the analysis because injection records should not be treated as oil production records.

## 4. Data Quality Assessment

Data quality checks were performed to identify missing values, unusual records, and potential issues that could affect the analysis.

### 4.1 Missing Values

One of the notable findings was the high number of missing values in the `BORE_WI_VOL` column.

| Column | Missing Records | Missing Percentage |
|---|---:|---:|
| BORE_WI_VOL | 9,928 | 63.50% |

The missing values in this column were considered during the assessment of data completeness. They were not automatically treated as zero because a missing value does not necessarily mean that no injection volume was recorded.

### 4.2 Production and Injection Classification

The dataset contains two main flow categories:

- Production: 9,161 records.
- Injection: 6,473 records.

Separating these categories was necessary to prevent injection records from distorting production analysis.

### 4.3 Data Quality Flags

Additional quality indicators were created to help identify records requiring attention.

These included:

- `FLAG_ANY_ISSUE`: identifies records with at least one flagged data quality issue.
- `NUMBER_OF_FLAGS`: records the number of quality flags associated with each observation.

These indicators support further investigation without automatically removing potentially useful records.

### 4.4 Data Quality Considerations

The following considerations were maintained during the analysis:

- Missing values were not automatically interpreted as zero.
- Injection records were separated from production records where necessary.
- Zero-production records were investigated rather than automatically deleted.
- Records with zero operating hours were excluded from oil production rate calculations where division by zero would occur.
- Water cut was undefined in months where both oil and water production were zero.

## 5. Oil Production Performance by Well

The analysis examined total oil production across the producing wells to identify their relative contributions to overall production.

### 5.1 Total Oil Production

The combined recorded oil production across the producing wells was 10,037,080.61.

The distribution by well was as follows:

| Well | Total Oil Production | Contribution (%) |
|---|---:|---:|
| F-12 H | 4,579,609.55 | 45.63 |
| F-14 H | 3,942,233.39 | 39.28 |
| F-11 H | 1,147,849.10 | 11.44 |
| F-1 C | 177,709.33 | 1.77 |
| F-15 D | 148,518.56 | 1.48 |
| F-5 AH | 41,160.68 | 0.41 |

### 5.2 Key Findings

- F-12 H was the largest oil-producing well, contributing 45.63% of total recorded oil production.
- F-14 H ranked second, contributing 39.28%.
- Together, F-12 H and F-14 H accounted for approximately 84.91% of total oil production.
- F-11 H contributed 11.44%, making it the third-largest producing well.
- F-1 C, F-15 D and F-5 AH each contributed less than 2% of total oil production.

### 5.3 Interpretation

Oil production was concentrated in two wells, F-12 H and F-14 H. Their combined contribution indicates that overall production performance was strongly influenced by these wells during the period covered by the dataset.

The lower contributions from the other producing wells suggest differences in their recorded production performance. Further investigation would be required to establish the operational or reservoir-related reasons for these differences.

### 5.4 Oil Production Contribution Chart

![Oil Production by Well](../charts/oil_production_by_well.png)

## 6. Annual and Monthly Oil Production Trends

The analysis examined changes in oil production over time to identify periods of high and low production.

### 6.1 Annual Oil Production

The annual analysis showed considerable variation in recorded oil production.

| Year | Total Oil Production |
|---|---:|
| 2008 | 1,764,375.15 |
| 2009 | 2,684,392.04 |
| 2010 | 1,689,902.55 |
| 2011 | 847,965.40 |
| 2012 | 574,206.33 |
| 2013 | 558,012.53 |
| 2014 | 743,107.49 |
| 2015 | 861,749.06 |
| 2016 | 313,370.06 |

### 6.2 Key Findings

- 2009 recorded the highest annual oil production, at 2,684,392.04.
- Production declined considerably between 2009 and 2013.
- Production increased in 2014 and 2015.
- 2016 recorded the lowest annual total in the table.

### 6.3 Data Coverage Considerations

The annual totals should be interpreted alongside the available data coverage.

- The 2008 records begin on 12 February, so the year is incomplete.
- The 2009 records cover 362 unique production dates.
- The 2016 records end on 17 September, so the year is also incomplete.

The lower 2016 total should therefore not be directly compared with complete calendar years.

### 6.4 Monthly Oil Production

The monthly analysis identified December 2008 as the month with the highest recorded oil production, at 276,638.95.

September 2012 recorded the lowest monthly production, at 2,669.01.

Further investigation of September 2012 showed that only F-12 H and F-14 H had recorded oil production during that month. The other wells' records included injection activity.

A comparison of August and October 2012 showed that oil production increased for both major producing wells in October.

### 6.5 Interpretation

The annual and monthly trends show that oil production varied considerably throughout the period under review.

The decline after the 2009 peak, followed by an increase in 2014 and 2015, indicates that production did not follow a continuous downward pattern.

These observations describe the recorded production history. They do not, on their own, establish the geological or operational causes of the changes.

### 6.6 Annual Oil Production Chart

![Annual Oil Production](../charts/annual_oil_production.png)

### 6.7 Monthly Oil Production Chart

![Monthly Oil Production](../charts/monthly_oil_production.png)

## 7. Oil Production Rate Analysis

The analysis examined monthly oil production per operating hour to compare production performance while accounting for differences in operating time.

### 7.1 Monthly Production Rate

The calculated rates showed differences across wells and months.

Key observations included:

- F-12 H recorded the highest monthly oil production rate of 223.71 in December 2008.
- F-14 H recorded the lowest valid monthly rate of 4.29 in June 2016.
- Production rates varied over time, reflecting changes in recorded oil volumes and operating hours.

### 7.2 Production Changes in the Two Major Wells

F-12 H and F-14 H were selected for further analysis because they contributed the largest shares of total oil production.

| Well | Latest Month with Positive Oil Production | Latest Positive Monthly Production | Change from Peak |
|---|---|---:|---:|
| F-12 H | August 2016 | 1,442.03 | -99.13% |
| F-14 H | July 2016 | 1,326.86 | -99.07% |

![Monthly Oil Production Trend for the Two Major Wells](../charts/monthly%20oil%20production%20trend%20top%20two%20wells.png)

The percentage changes compare each well's latest month with positive recorded oil production against its highest monthly production.

### 7.3 Interpretation

Both major wells recorded substantially lower monthly oil production in their latest positive-production months compared with their respective peak months.

This comparison shows a considerable difference between peak and later recorded production. It should not be interpreted as an annual decline rate or as proof of reservoir depletion.

Additional reservoir, well intervention and operational information would be required to establish the causes of the changes.

### 7.4 Monthly Oil Production Rate by Well

![Monthly Oil Production Rate by Well](../charts/Monthly%20Oil%20Production%20Rate%20by%20Well.png)

## 8. Investigation of Zero-Production Periods

The analysis identified months in which some wells recorded zero oil production. These records were investigated to determine whether they also showed zero operating hours.

### 8.1 Summary of Zero-Production Records

| Well | Months Analysed | Zero-Production Months | Percentage |
|---|---:|---:|---:|
| F-14 H | 104 | 7 | 6.73% |
| F-15 D | 33 | 3 | 9.09% |
| F-12 H | 104 | 2 | 1.92% |
| F-5 AH | 6 | 1 | 16.67% |
| F-11 H | 39 | 0 | 0% |
| F-1 C | 25 | 0 | 0% |

### 8.2 Identified Zero-Production Months

- F-12 H: December 2014 and September 2016.
- F-14 H: February to June 2008, August 2016 and September 2016.
- F-15 D: December 2014, August 2016 and September 2016.
- F-5 AH: September 2016.

### 8.3 Further Investigation of F-14 H

A closer examination of F-14 H showed two periods with zero recorded operating hours and zero oil, gas and water production:

- February to June 2008.
- August to September 2016.

The records indicate that the well was recorded with no operating hours during these periods. The dataset does not establish why the well was not operating.

### 8.4 Interpretation

Zero-production records are important when assessing well performance. They should not automatically be treated as missing data or removed from the analysis.

In this dataset, the investigation showed that some zero-production periods coincided with zero operating hours. Further operational records would be needed to determine the reasons for these periods.

## 9. Water Production Analysis

The analysis examined water production in relation to oil production using the water-to-oil ratio (WOR) and water cut.

### 9.1 Treatment of Negative Water Measurements

Four records in the production data contained negative water production values. These records were identified during the analysis:

- F-12 H: two records, with a combined negative measurement magnitude of 472.03.
- F-14 H: two records, with a combined negative measurement magnitude of 60.14.

The negative measurements were retained in the original dataset. However, a separate copy of the production data was used for water-ratio calculations, with negative water volumes treated as zero.

A sensitivity check compared the results obtained using the original measurements with those obtained after this adjustment. The effect on the cumulative ratios was small. For example, the cumulative water cut for F-12 H changed from 59.873% to 59.875%. The difference was approximately 0.002 percentage points.

The cumulative WOR values remained unchanged when rounded to three decimal places.

The adjustment was therefore applied only to the derived water-ratio calculations. The original production measurements were not overwritten.

### 9.2 Water-to-Oil Ratio by Well

| Well | Water-to-Oil Ratio |
|---|---:|
| F-14 H | 1.806 |
| F-12 H | 1.492 |
| F-1 C | 1.167 |
| F-11 H | 0.950 |
| F-15 D | 0.353 |
| F-5 AH | 0.329 |

F-14 H recorded the highest water-to-oil ratio, followed by F-12 H. F-5 AH recorded the lowest ratio, although its production history was limited.

### 9.3 Cumulative Water Cut by Well

| Well | Cumulative Water Cut |
|---|---:|
| F-14 H | 64.37% |
| F-12 H | 59.88% |
| F-1 C | 53.84% |
| F-11 H | 48.73% |
| F-15 D | 26.07% |
| F-5 AH | 24.74% |

F-14 H and F-12 H recorded the highest cumulative water-cut percentages among the wells included in this comparison.

### 9.4 Monthly Water Cut Trends

The monthly water-cut analysis focused on F-12 H and F-14 H, the two largest contributors to total oil production.

F-14 H recorded consistently high monthly water-cut values during the later part of the period examined. Its monthly water cut increased from 92.75% in February 2015 to 96.73% in April 2016. It remained high at 96.62% in July 2016, its latest month with positive recorded oil and water production.

For F-12 H, the water cut reached 88.35% in August 2016, its latest month with positive recorded oil and water production.

Water-cut values were undefined in months where both oil and water production were zero. This applied to September 2016 for F-12 H and August and September 2016 for F-14 H.

### 9.5 Interpretation

The results show that water production formed a substantial proportion of the combined oil and water production for some wells, particularly F-14 H and F-12 H.

The high monthly water-cut values recorded for F-14 H during the later period indicate a change in the relationship between water and oil production. The sensitivity check also showed that treating the four negative water measurements as zero had only a small effect on the calculated ratios.

The production data alone cannot establish the cause of these patterns. Further investigation would require relevant reservoir and well-operation information.

### 9.6 Monthly Water Cut Trend Chart

![Monthly Water Cut Trends](../charts/monthly%20water%20cut%20trends%20f-12H%20and%20f-14H.png)

## 10. Overall Findings

The exploratory analysis produced the following key findings:

1. The dataset contains 15,634 records covering seven wells, with both production and injection activities.
2. F-12 H and F-14 H contributed a combined 84.91% of the recorded oil production.
3. Annual oil production reached its highest level in 2009, followed by a decline through 2013 and an increase in 2014 and 2015.
4. Monthly production rates varied across wells and over time.
5. Some zero-production periods coincided with zero recorded operating hours.
6. F-14 H and F-12 H recorded the highest cumulative water-cut percentages among the wells analysed.
7. F-14 H showed consistently high monthly water-cut values during the later period examined, reaching 96.73% in April 2016.
8. Four records contained negative water production measurements. These were retained in the original dataset but treated as zero in the separate calculations of WOR and water cut. The sensitivity check showed that this adjustment had only a small effect on the cumulative results.

## 11. Limitations of the Analysis

The findings should be considered in light of the following limitations:

- The dataset contains missing values, including substantial missingness in the `BORE_WI_VOL` column. These missing values were not automatically treated as zero.
- The 2008 and 2016 annual production totals cover incomplete calendar years, which limits direct comparisons with complete years.
- Some wells have shorter production histories than others, which affects comparisons of their total production.
- The dataset does not provide sufficient reservoir or operational information to establish the causes of changes in production or water-cut patterns.
- Zero-production records do not, by themselves, explain why a well was not producing.
- Four negative water measurements were treated as zero only in the separate calculations of WOR and water cut. The original measurements were retained.
- Production volumes and calculated ratios are reported using the values available in the dataset; their measurement units have not been independently verified.

## 12. Conclusion

The exploratory data analysis provided an overview of oil and water production performance across seven wells using historical production records from the Volve dataset.

The analysis examined differences in well-level oil production, annual and monthly production trends, operating-hour-adjusted production rates, zero-production periods, and water production patterns.

The investigation also considered data quality issues that could affect interpretation, including missing values, negative water measurements and periods of zero production. A separate analysis copy was used to prevent negative water measurements from affecting the calculated water-to-oil ratios and water-cut values, while preserving the original measurements.

The findings provide a basis for further analysis and reporting. Additional reservoir, well-intervention and operational information would be needed to explain the underlying causes of the observed production patterns.