Assumptions and Decisions

1. Assumptions

1. The supplied practice-data.csv is considered a fictional practice dataset.
2. The original dataset is kept unchanged.
3. Customer IDs are treated as text values.
4. Missing values are inspected before data preparation.
5. Contract categories are assumed to be Monthly, Quarterly and Annual.
6. The churn column is treated as the target variable.

2. Decisions

1. Python and Pandas are used for data preparation.
2. A separate copy of the original dataset is created.
3. Contract types are encoded using a fixed mapping:
   - Monthly = 0
   - Quarterly = 1
   - Annual = 2
4. The churn column is not used for contract encoding.
5. Missing values are not silently replaced.
6. Unknown contract categories are flagged.
7. Original column names are retained.
8. Repeated customer IDs are not automatically deleted.

3. Limitations

The dataset contains 160 records but only 8 unique customer IDs. The meaning of repeated IDs is not explained in the supplied documents. This must be clarified before model training and data splitting.

4. Conclusion

These assumptions and decisions help maintain data quality, transparency and reproducibility throughout the project.