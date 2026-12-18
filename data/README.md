# Data

`dataset.csv` is the *Predict Students' Dropout and Academic Success* dataset (4,424 students, 34 features and a 3-class target: Dropout, Enrolled, Graduate), collected at a Portuguese higher education institution. It covers demographics, enrolment details, family background, macroeconomic indicators and first and second semester academic results.

- **Source:** UCI Machine Learning Repository, also distributed on Kaggle as "Higher Education Predictors of Student Retention".
- **License:** CC BY 4.0.
- **Format:** comma-separated CSV with a header row. The first column name carries a byte order mark, so read it with `encoding="utf-8-sig"`.

## Citation

Realinho, V., Machado, J., Baptista, L., and Martins, M. V. (2022). Predicting Student Dropout and Academic Success. *Data*, 7(11), 146.

## Note

The file is included unmodified so the notebook can reproduce every result. Prior uses 10 engineered features from it. The `Course` column is not used because its programs belong to a single Portuguese institution.
