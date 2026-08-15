# Student Performance Analysis

## Week 1 — Data Acquisition, Cleaning and Exploratory Data Analysis

This project explores student performance using the UCI Student Performance dataset.

The objective was to demonstrate a complete introductory data-science workflow including data acquisition, data validation, cleaning, exploratory analysis, visualization, and interpretation.

## Project Objective

The analysis investigates:

- Overall distribution of final mathematics grades
- Relationship between study time and final grades
- Relationship between school absences and final grades
- Relationship between previous academic failures and final grades
- Relationship between parental education and final grades

## Dataset

The Mathematics course dataset contains:

- 395 student records
- 33 variables
- Demographic information
- Family background
- Study habits
- Academic history
- Absences
- First and second period grades
- Final grade (`G3`)

The final Mathematics grade (`G3`) ranges from 0 to 20.

## Data Cleaning

The dataset was evaluated for:

- Missing values
- Duplicate records
- Data types
- Categorical consistency
- Valid numerical ranges

### Results

- Missing values: **0**
- Duplicate rows: **0**

Because the dataset did not contain missing or duplicate observations, no unnecessary imputation or row removal was performed.

## Key Findings

### Final Grade

- Mean final grade: **10.42**
- Median final grade: **11**
- Most frequent grade: **10**

### Study Time

Students reporting 5–10 hours of weekly study had the highest average final grade:

**11.40**

### Absences

The Pearson correlation between absences and final grade was:

**0.0342**

This indicates almost no linear relationship between the two variables.

### Previous Failures

Average final grade decreased as the number of previous failures increased:

| Previous Failures | Average G3 |
|---:|---:|
| 0 | 11.25 |
| 1 | 8.12 |
| 2 | 6.24 |
| 3 | 5.69 |

### Parental Education

Higher parental education generally corresponded with higher average student grades among sufficiently represented groups.

## Visualizations

### Final Grade Distribution

![Final Grade Distribution](visualizations/final_grade_distribution.png)

### Study Time vs Final Grade

![Study Time](visualizations/studytime_vs_final_grade.png)

### Absences vs Final Grade

![Absences](visualizations/absences_vs_final_grade.png)

### Previous Failures vs Final Grade

![Failures](visualizations/failures_vs_final_grade.png)

### Parental Education vs Final Grade

![Parental Education](visualizations/parental_education_vs_final_grade.png)

## Technologies

- Python
- Pandas
- Matplotlib
- Seaborn

## Project Structure

```text
week1-data-science/
│
├── data/
│   └── raw/
│       └── README.md
│
├── visualizations/
│   ├── final_grade_distribution.png
│   ├── studytime_vs_final_grade.png
│   ├── absences_vs_final_grade.png
│   ├── failures_vs_final_grade.png
│   └── parental_education_vs_final_grade.png
│
├── analysis.py
├── visualization.py
├── requirements.txt
├── .gitignore
└── README.md