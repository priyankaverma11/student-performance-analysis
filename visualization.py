import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/raw/student-mat.csv", sep=";")

grade_counts = df["G3"].value_counts().sort_index()

# Visualization 1 : FINAL GRADE DISTRIBUTION
plt.figure(figsize=(10, 6))

plt.bar(grade_counts.index, grade_counts.values)

plt.title("Distribution of Final Mathematics Grades")
plt.xlabel("Final Grade (G3)")
plt.ylabel("Number of Students")
plt.xticks(range(0, 21))

plt.tight_layout()

plt.savefig(
    "visualizations/final_grade_distribution.png",
    dpi=300
)

plt.show()
plt.close()

# Visualization 2: Study time vs final grade

studytime_labels = {
    1: "<2 hours",
    2: "2–5 hours",
    3: "5–10 hours",
    4: ">10 hours"
}

plot_df = df.copy()
plot_df["studytime_label"] = plot_df["studytime"].map(studytime_labels)

plt.figure(figsize=(10, 6))

sns.boxplot(
    data=plot_df,
    x="studytime_label",
    y="G3",
    order=studytime_labels.values()
)

plt.title("Final Mathematics Grade by Weekly Study Time")
plt.xlabel("Weekly Study Time")
plt.ylabel("Final Grade (G3)")

plt.tight_layout()

plt.savefig(
    "visualizations/studytime_vs_final_grade.png",
    dpi=300
)

plt.show()
plt.close()
# Visualization 3: Absences vs Final Grade
plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="absences",
    y="G3",
     alpha=0.65
)

plt.title("Final Mathematics Grade by Number of Absences")
plt.xlabel("Number of Absences")
plt.ylabel("Final Grade (G3)")

plt.tight_layout()

plt.savefig(
    "visualizations/absences_vs_final_grade.png",
    dpi=300
)

plt.show()
plt.close()

# Visualization 4: Previous failures vs final grade

plt.figure(figsize=(10, 6))

sns.boxplot(
    data=df,
    x="failures",
    y="G3"
)

plt.title("Final Mathematics Grade by Previous Class Failures")
plt.xlabel("Number of Previous Class Failures")
plt.ylabel("Final Grade (G3)")

plt.tight_layout()

plt.savefig(
    "visualizations/failures_vs_final_grade.png",
    dpi=300
)

plt.show()
plt.close()
# Visualization 5: Parental education vs final grade

education_labels = {
    0: "None",
    1: "Primary",
    2: "5th–9th",
    3: "Secondary",
    4: "Higher"
}

education_summary = pd.DataFrame({
    "Education": ["None", "Primary", "5th–9th", "Secondary", "Higher"],
    "Mother": [
        df.groupby("Medu")["G3"].mean().get(0),
        df.groupby("Medu")["G3"].mean().get(1),
        df.groupby("Medu")["G3"].mean().get(2),
        df.groupby("Medu")["G3"].mean().get(3),
        df.groupby("Medu")["G3"].mean().get(4)
    ],
    "Father": [
        df.groupby("Fedu")["G3"].mean().get(0),
        df.groupby("Fedu")["G3"].mean().get(1),
        df.groupby("Fedu")["G3"].mean().get(2),
        df.groupby("Fedu")["G3"].mean().get(3),
        df.groupby("Fedu")["G3"].mean().get(4)
    ]
})

education_summary.plot(
    x="Education",
    y=["Mother", "Father"],
    kind="bar",
    figsize=(10, 6)
)

plt.title("Average Final Grade by Parental Education")
plt.xlabel("Parental Education Level")
plt.ylabel("Average Final Grade (G3)")
plt.xticks(rotation=0)
plt.legend(title="Parent")

plt.tight_layout()

plt.savefig(
    "visualizations/parental_education_vs_final_grade.png",
    dpi=300
)

plt.show()
plt.close()