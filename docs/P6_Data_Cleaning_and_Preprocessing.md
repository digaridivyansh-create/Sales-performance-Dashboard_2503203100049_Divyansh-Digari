**P6 – DATA CLEANING AND PREPROCESSING**

**Project Title:** Sales Performance Dashboard\
**Project:** B.Tech – Second Year\
**Programming Language:** Python 3.13.14\
**Data Processing:** Python CSV Module\
**Dataset Type:** Synthetic Retail Sales Dataset

**1. Introduction**

Data cleaning is an important step in the data analytics process. It involves identifying and handling missing values, duplicate records, invalid data and inconsistent information.

The purpose of this stage is to prepare the synthetic retail sales dataset for accurate analysis and dashboard development.

In this project, Python was used to clean the five CSV datasets containing customer, product, region, sales and return information.

The original raw datasets were preserved separately, while the cleaned datasets were stored in the data/clean/ directory.

**2. Objectives of Data Cleaning**

The main objectives of this stage are:

1.  Identify and remove exact duplicate sales records.

2.  Handle missing region identification values.

3.  Identify invalid sales quantities.

4.  Detect and flag unusually high discount percentages.

5.  Validate the relationship between sales and return records.

6.  Preserve invalid records separately for further investigation.

7.  Generate a data-quality log to document the cleaning operations.

**3. Tools and Technologies Used**

| **Tool / Technology** | **Purpose**                          |
|-----------------------|--------------------------------------|
| Python 3.13.14        | Execution of the cleaning program    |
| Python CSV Module     | Reading and writing CSV files        |
| PowerShell            | Running and verifying Python scripts |
| Visual Studio Code    | Writing and managing Python code     |
| CSV Files             | Storing raw and cleaned datasets     |

**Implementation Note:** The cleaning program uses Python's built-in CSV module. Pandas could not be loaded in the current Windows environment because its compiled component was blocked by an Application Control policy.

**4. Data Cleaning Workflow**

The following workflow describes the data-cleaning process.

**Figure 1: Data Cleaning Workflow**

START

\|

v

Read Raw CSV Files

\|

v

Remove Exact Duplicates

\|

v

Recover Missing Region IDs

\|

v

Identify Invalid Quantities

\|

v

Flag High Discounts

\|

v

Validate Return References

\|

v

Save Cleaned CSV Files

\|

v

Generate Data Quality Log

\|

v

END

The original files in data/raw/ remain unchanged throughout this process.

**5. Data Quality Issues Identified**

The synthetic dataset contained intentionally introduced data-quality issues.

The following issues were identified during validation:

| **S. No.** | **Data Quality Issue** | **Number of Affected Rows** |
|----|----|----|
| 1 | Exact duplicate sales records | 8 |
| 2 | Missing sales region IDs | 10 |
| 3 | Zero or negative sales quantities | 6 |
| 4 | Discounts above 50% | 8 |
| 5 | Unmatched return references in raw data | 0 |

These issues were handled using specific cleaning and validation rules.

**6. Data Cleaning Methods Applied**

**6.1 Removal of Duplicate Records**

The sales dataset contained eight additional exact duplicate rows.

The Python program identified duplicate rows by comparing all column values. The first occurrence was retained, and subsequent exact copies were removed.

**Result:** Eight duplicate records were removed.

**6.2 Handling Missing Region IDs**

Ten sales records contained missing region identification values.

The missing region IDs were recovered using the corresponding customer records and their region information.

All ten missing values were successfully recovered.

**Result:** Ten region IDs recovered and zero unresolved records.

**6.3 Handling Invalid Sales Quantities**

Six sales records contained zero or negative quantities.

These records were not included in the cleaned sales dataset. Instead, they were stored separately in:

sales_invalid_quantity_quarantine.csv

This allows the records to be reviewed without permanently deleting them.

**Result:** Six invalid quantity records quarantined.

**6.4 Handling High Discount Percentages**

Eight sales records contained discount percentages above 50%.

These records were flagged for further investigation. They were retained in the cleaned sales dataset because a high discount value should be investigated rather than automatically deleted.

A separate review file was generated:

sales_high_discount_review.csv

**Result:** Eight records flagged and retained in cleaned sales data.

**6.5 Validation of Return Records**

The returns dataset was checked against the cleaned sales records using sales_id.

All 300 return records had matching sales references.

No unmatched return records were found.

**Result:** 300 return records retained and zero unmatched records.

**7. Final Data Cleaning Results**

The following table presents the actual results obtained after executing the Python cleaning program.

| **S. No.** | **Cleaning Operation** | **Records Processed / Affected** | **Result** |
|----|----|----|----|
| 1 | Original sales records | 3,008 | Input records |
| 2 | Duplicate records removed | 8 | Removed |
| 3 | Missing region IDs recovered | 10 | Recovered |
| 4 | Unresolved region records | 0 | None |
| 5 | Invalid quantity records | 6 | Quarantined |
| 6 | High discount records | 8 | Flagged |
| 7 | Final cleaned sales records | 2,994 | Retained |
| 8 | Original return records | 300 | Input records |
| 9 | Cleaned return records | 300 | Retained |
| 10 | Unmatched return records | 0 | None |

The final sales record count was calculated as:

**Final Cleaned Sales Records = Original Sales Records − Duplicate Records − Invalid Quantity Records**

3,008 − 8 − 6 = **2,994 records**

The eight high-discount records remain included in the final cleaned sales dataset.

**8. Cleaned Dataset Overview**

After completing the cleaning process, the following five datasets were available in the data/clean/ directory.

| **S. No.** | **Dataset File** | **Number of Cleaned Records** |
|------------|------------------|-------------------------------|
| 1          | customers.csv    | 500                           |
| 2          | products.csv     | 60                            |
| 3          | regions.csv      | 5                             |
| 4          | sales.csv        | 2,994                         |
| 5          | returns.csv      | 300                           |

The cleaned sales dataset contains 2,994 records after duplicate removal and invalid quantity quarantine.

**9. Quarantine and Review Files**

Certain records were stored separately instead of being silently deleted.

| **File Name** | **Purpose** |
|----|----|
| sales_invalid_quantity_quarantine.csv | Stores sales records with zero or negative quantities |
| sales_unresolved_region_quarantine.csv | Stores sales records whose region could not be recovered |
| sales_high_discount_review.csv | Stores sales records with discounts above 50% |
| returns_unmatched_quarantine.csv | Stores return records without a matching cleaned sales record |

The quarantine files support transparency and make it possible to investigate data-quality problems later.

**10. Data Quality Log**

A data-quality log was generated automatically at:

reports/data_quality_log.csv

The log contains the following information:

1.  Issue – Name of the identified data-quality issue.

2.  Rows Affected – Number of records affected by the issue or operation.

3.  Rule Applied – Description of the cleaning method used.

The log provides an audit trail of the cleaning operations and helps maintain transparency in the data preparation process.

**11. Project Folder Organization**

The following folder structure is used to organize the raw and cleaned datasets.

Sales Performance Dashboard/

\|

\|-- data/

\| \|

\| \|-- raw/

\| \| \|-- customers.csv

\| \| \|-- products.csv

\| \| \|-- regions.csv

\| \| \|-- sales.csv

\| \| \|-- returns.csv

\| \|

\| \|-- clean/

\| \|-- customers.csv

\| \|-- products.csv

\| \|-- regions.csv

\| \|-- sales.csv

\| \|-- returns.csv

\| \|-- sales_invalid_quantity_quarantine.csv

\| \|-- sales_high_discount_review.csv

\| \|-- sales_unresolved_region_quarantine.csv

\| \|-- returns_unmatched_quarantine.csv

\|

\|-- python/

\| \|-- generate_data.py

\| \|-- clean_data.py

\|

\|-- reports/

\|-- data_quality_log.csv

The raw folder preserves the original generated datasets, while the clean folder contains the prepared datasets and separate review files.

**12. Conclusion**

The data-cleaning stage was successfully completed using Python.

Eight exact duplicate sales records were removed, ten missing region IDs were recovered, and six invalid quantity records were quarantined. Eight high-discount records were flagged for investigation while being retained in the cleaned sales dataset.

The final cleaned sales dataset contains 2,994 records, while all 300 return records were retained.

A separate data-quality log was also generated to document the cleaning operations.

The cleaned datasets are now ready for the next stage of the Sales Performance Dashboard project, which involves database design, SQLite development and SQL-based analysis.
