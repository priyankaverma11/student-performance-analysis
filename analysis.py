import pandas as pd


# --------------------------------------------------
# 1. Load Dataset
# --------------------------------------------------

df = pd.read_csv("data/raw/student-mat.csv", sep=";")


# --------------------------------------------------
# 2. Basic Dataset Information
# --------------------------------------------------

print("===== DATASET OVERVIEW =====")

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)


# --------------------------------------------------
# 3. Data Quality Checks
# --------------------------------------------------

print("\n===== DATA QUALITY CHECKS =====")

# Missing values
missing_values = df.isnull().sum()

print("\nMissing values by column:")
print(missing_values)

print("\nTotal missing values:")
print(missing_values.sum())


# Duplicate rows
duplicate_count = df.duplicated().sum()

print("\nDuplicate rows:")
print(duplicate_count)


# --------------------------------------------------
# 4. Categorical Data Validation
# --------------------------------------------------

categorical_columns = df.select_dtypes(include="str").columns

print("\nCategorical variables:")

for column in categorical_columns:
    print(f"{column}: {df[column].unique().tolist()}")


# --------------------------------------------------
# 5. Numerical Summary
# --------------------------------------------------

print("\n===== DESCRIPTIVE STATISTICS =====")

print(df.describe())


# --------------------------------------------------
# 6. Final Grade Analysis
# --------------------------------------------------

print("\n===== FINAL GRADE ANALYSIS =====")

print("\nFinal grade distribution:")
print(df["G3"].value_counts().sort_index())


# --------------------------------------------------
# 7. Study Time Analysis
# --------------------------------------------------

print("\n===== STUDY TIME ANALYSIS =====")

print("\nStudy time distribution:")
print(df["studytime"].value_counts().sort_index())

print("\nAverage final grade by study time:")
print(df.groupby("studytime")["G3"].mean())


# --------------------------------------------------
# 8. Absence Analysis
# --------------------------------------------------

print("\n===== ABSENCE ANALYSIS =====")

correlation = df["absences"].corr(df["G3"])

print("\nCorrelation between absences and G3:")
print(correlation)

print("\nAbsence statistics:")
print(df["absences"].describe())


# --------------------------------------------------
# 9. Previous Failures Analysis
# --------------------------------------------------

print("\n===== PREVIOUS FAILURES ANALYSIS =====")

print("\nPrevious failures distribution:")
print(df["failures"].value_counts().sort_index())

print("\nAverage final grade by previous failures:")
print(df.groupby("failures")["G3"].mean())


# --------------------------------------------------
# 10. Parental Education Analysis
# --------------------------------------------------

print("\n===== PARENTAL EDUCATION ANALYSIS =====")

print("\nMother's education distribution:")
print(df["Medu"].value_counts().sort_index())

print("\nAverage final grade by mother's education:")
print(df.groupby("Medu")["G3"].mean())

print("\nFather's education distribution:")
print(df["Fedu"].value_counts().sort_index())

print("\nAverage final grade by father's education:")
print(df.groupby("Fedu")["G3"].mean())


# --------------------------------------------------
# 11. Analysis Complete
# --------------------------------------------------

print("\n===== ANALYSIS COMPLETE =====")