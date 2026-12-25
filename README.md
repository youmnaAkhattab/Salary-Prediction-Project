# Salary Prediction Project 💰

Predicts an employee's annual salary from age, gender, education level, job title, years of experience and country, with a Streamlit interface.

**Live demo:** https://salary-prediction-project-yaf3tsm3dgdwdpnnmktppm.streamlit.app/

## Dataset
`Data/Salary_Data_Based_country_and_race.csv` (6,704 rows).
Source: https://www.kaggle.com/datasets/amirmahdiabbootalebi/salary-by-job-title-and-country

## Pipeline
1. **Cleaning:** removed the index column, missing values, `Race` (to avoid bias), salaries below 20,000 and implausible age/experience rows; unified education labels.
2. **EDA:** salary distribution, salary by experience, education and country, correlations.
3. **Preprocessing:** one-hot encoding (rare job titles grouped) and standard scaling inside a scikit-learn pipeline.
4. **Modeling:** Linear Regression, Random Forest and XGBoost compared with `GroupKFold`, then XGBoost tuned with `RandomizedSearchCV`.

Rows with the same age, gender, education, job title and experience are kept on the same side of the split to reduce data leakage.

## Results

| Model | Cross-validation MAE (default settings) |
|---|---|
| Linear Regression | 17,845 |
| Random Forest | 13,141 |
| XGBoost | 12,499 |

**Tuned XGBoost on the test set:** MAE 9,301, RMSE 13,765, R² 0.931

## Limitations
- Country has very little effect in this dataset.
- The data states no currency or year; the app shows US dollars.

## Project structure
```
├── app.py
├── Salary_Prediction.ipynb
├── requirements.txt
├── Data/
└── model/
    ├── predict.py
    └── salary_model.pkl
```
