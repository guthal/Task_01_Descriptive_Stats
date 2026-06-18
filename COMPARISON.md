# Comparison: Pure Python vs Pandas

**Q: Do pure Python and Pandas results match?**

A: Yes. The statistical results produced by the Pure Python and Pandas implementations match almost exactly.The following comparison shows representative output from both implementations:

Metric | Pure Python | Pandas
--- | --- | ---
Total Rows | 246,745 | 246,745
Total Columns | 40 | 40
Missing values in bylines | 1,009 | 1,009
Missing values in ad_delivery_stop_time | 2,159 | 2,159
Mean illuminating_scam | 0.071633 | 0.071633
Mean illuminating_msg_type_advocacy | 0.548631 | 0.548631
Mean illuminating_incivility | 0.187526 | 0.187526
Unique page_id values | 4,475 | 4,475
Most common page_name | Kamala Harris | Kamala Harris

**Q: Where do they differ?**

A: The main difference is how data types and missing values are handled.

- Pure Python had to manually determine whether each column was numeric or categorical.
- This required attempting conversions, handling missing values, and making decisions about classification.
- Pandas automatically inferred data types for most columns.

**Q: Did Pandas infer types differently?**

A: Pandas type inference did most of the work automatically.

- The 26 `illuminating_*` columns were recognized as numeric (`int64`).
- Most other columns were identified as strings.
- Fields such as `spend`, `impressions`, and `estimated_audience_size` were stored as string representations of ranges rather than true numeric values.

Because those fields contain JSON-like ranges instead of exact numbers, both implementations classified them as categorical variables rather than numeric variables.

**Q: How did each handle missing values?**

A: Both produced the same missing-value counts.

Column | Missing Values
--- | ---
ad_delivery_stop_time | 2,159
bylines | 1,009
estimated_audience_size | 579

All other columns contained complete data.

- Pandas handled missing values automatically using `NaN` representations and built-in functions such as `isna()`.
- In Pure Python, missing values had to be detected manually by checking for empty strings and null-like values before calculations.

This manual detection was one of the largest implementation differences between the two approaches.

**Q: What decisions did pure Python force you to make manually?**

A: Several manual decisions were required in the Pure Python implementation:

1. Type detection
   - Determine whether a column is numeric or categorical.
   - Decide how many conversion failures are acceptable before treating a column as text.

2. Missing-value handling
   - Explicitly ignore missing values when calculating means, standard deviations, medians, and frequency counts.

3. Statistical calculations
   - Implement mean, median, standard deviation, frequency distributions, and mode manually.
   - Pandas provides built-in methods such as `describe()`, `mean()`, `median()`, `std()`, and `value_counts()`.

4. Edge cases
   - Handle empty columns.
   - Handle columns with only one unique value.
   - Handle columns with all zeros.
   - Handle columns containing mixed types.

Pandas handled these situations gracefully without additional custom code.