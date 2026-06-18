# Task 01: Descriptive Statistics with and without Pandas

## Project Description

This project analyzes the 2024 Facebook Political Ads dataset using two different approaches:

1. **Pure Python Analysis** (`pure_python_stats.py`) using only Python's standard library.
2. **Pandas Analysis** (`pandas_stats.py`) using the Pandas data analysis library.

The objective is to compute descriptive statistics, identify data quality issues, explore patterns within the dataset, and compare manual statistical computation with a library-based approach.

The dataset contains Facebook advertisements related to the 2024 United States Presidential Election. Each row represents an advertisement purchase by an organization whose advertisement mentions one or more presidential candidates.

---

## Dataset Source and Placement Instructions

Dataset Source:

2024 Facebook Political Ads Dataset

Download the dataset from the course-provided Google Drive link.

After downloading, place the CSV file inside the following directory:

```text
Task_01_Descriptive_Stats/
│
├── data/
│   └── 2024_fb_ads_president_scored_anon.csv
│
├── pure_python_stats.py
├── pandas_stats.py
├── README.md
├── requirements.txt
```

The dataset file is intentionally excluded from this repository to comply with assignment requirements.

---

## How to Run pure_python_stats.py

This script uses only Python's standard library and requires no additional dependencies.

Run:

```bash
python pure_python_stats.py
```

The script performs:

* Dataset loading using csv.DictReader
* Missing value analysis
* Data type inference
* Descriptive statistics for numeric columns:

  * Count
  * Mean
  * Median
  * Minimum
  * Maximum
  * Standard Deviation
* Frequency analysis for categorical columns:

  * Unique value count
  * Mode
  * Top 5 most frequent values

---

## How to Run pandas_stats.py

Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
python pandas_stats.py
```

The script performs:

* Dataset loading using Pandas
* Shape and data type inspection
* Missing value counts and percentages
* Summary statistics using DataFrame.describe()
* Frequency analysis using value_counts()
* Validation of results against the Pure Python implementation

---

## Summary of Findings

### Dataset Overview

* Total Records: 246,745
* Total Columns: 40
* Numeric Columns: 26
* Categorical Columns: 14

### Missing Data

The dataset is largely complete.

Columns containing missing values:

| Column                  | Missing Values |
| ----------------------- | -------------- |
| ad_delivery_stop_time   | 2,159          |
| bylines                 | 1,009          |
| estimated_audience_size | 579            |

All other columns contain complete information.

### Major Organizations

The organizations generating the largest number of advertisements were:

| Organization     | Ads    |
| ---------------- | ------ |
| Kamala Harris    | 55,503 |
| Donald J. Trump  | 23,988 |
| Joe Biden        | 14,822 |
| The Daily Scroll | 10,461 |
| Kamala HQ        | 7,564  |

Advertising activity was heavily concentrated among a relatively small number of organizations.

### Candidate Mentions

Most frequently mentioned candidates:

| Candidate       | Mentions |
| --------------- | -------- |
| Donald Trump    | 53,182   |
| Kamala Harris   | 31,019   |
| President Trump | 14,580   |
| Joe Biden       | 14,059   |

Trump-related mentions dominated the dataset, even though Harris-affiliated organizations generated the largest number of advertisements.

### Advertising Activity Over Time

Advertising activity increased dramatically during the final weeks before Election Day.

Most common ad creation dates:

* October 27, 2024
* October 28, 2024
* October 26, 2024

The most common advertisement stop date was:

* November 5, 2024 (Election Day)

This suggests campaigns concentrated advertising efforts immediately before voting.

### Messaging Patterns

Most common message types:

| Message Type         | Percentage |
| -------------------- | ---------- |
| CTA (Call To Action) | 57.3%      |
| Advocacy             | 54.9%      |
| Issue-based          | 38.2%      |
| Attack Ads           | 27.2%      |

The data suggests campaigns focused heavily on voter engagement, fundraising, and mobilization rather than policy discussion.

### Interesting Observation

Although thousands of organizations appeared in the dataset, a relatively small group generated a disproportionately large share of political advertisements. This indicates a highly concentrated digital advertising ecosystem.

---

## Comparison of Pure Python vs Pandas

### Do the Results Match?

Yes.

Both implementations produced nearly identical results for:

* Counts
* Means
* Medians
* Standard deviations
* Missing values
* Frequency distributions

Minor differences were limited to output formatting and rounding precision.

### Advantages of Pure Python

* Full transparency of calculations.
* Better understanding of statistical methods.
* Complete control over data processing.
* No external dependencies.

### Disadvantages of Pure Python

* Significantly more code.
* Manual handling of missing values.
* Manual type inference.
* Greater risk of implementation errors.

### Advantages of Pandas

* Very concise implementation.
* Automatic type detection.
* Built-in statistical functions.
* Efficient processing of large datasets.
* Easier exploratory analysis.

### Disadvantages of Pandas

* Less visibility into underlying calculations.
* Easy to overlook assumptions made automatically by the library.

### Key Lesson Learned

The Pure Python implementation demonstrated how descriptive statistics are computed internally and highlighted the importance of data cleaning and type detection. Pandas dramatically reduced development effort but abstracts away many of the decisions that researchers must understand when working with real-world datasets.

Overall, both approaches produced consistent results, validating the correctness of the statistical analysis while illustrating the tradeoff between transparency and productivity.
