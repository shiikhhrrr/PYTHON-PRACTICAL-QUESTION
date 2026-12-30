
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i}" for i in range(1, 21)],

    "Python": [78,85,67,90,56,72,88,91,63,75,
               82,69,95,58,77,84,73,89,61,80],

    "Java": [75,80,70,92,60,68,85,94,65,78,
             79,72,91,55,81,86,74,88,62,83],

    "Maths": [82,76,72,88,59,74,90,86,68,80,
              84,71,93,57,79,87,75,91,64,82],

    "English": [70,82,75,85,62,78,88,90,69,73,
                80,74,92,60,77,83,71,89,66,81],

    "DSA": [80,88,69,91,55,76,87,93,64,79,
            83,70,96,58,82,85,72,90,63,84]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "Maths", "English", "DSA"]

df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df["Total"] / len(subjects)

def grade(x):
    if x >= 80:
        return "A"
    elif x >= 70:
        return "B"
    elif x >= 60:
        return "C"
    elif x >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

averages = df[subjects].mean()

print("Student Results:")
print(df)

print("\nSubject Averages:")
print(averages)

print("\nGrade Distribution:")
print(df["Grade"].value_counts())

# BAR CHART

plt.figure(figsize=(9, 5))

bars = plt.bar(subjects, averages, label="Average Marks")

plt.bar_label(bars, fmt="%.1f")

plt.title("Average Marks by Subject")
plt.ylabel("Average Marks")
plt.grid(axis="y", alpha=0.3)
plt.legend()

plt.tight_layout()
plt.savefig("subject_averages.png", dpi=300)

# PIE CHART

plt.figure(figsize=(7, 7))

counts = df["Grade"].value_counts().sort_index()

top_index = counts.values.argmax()

explode = [
    0.1 if i == top_index else 0
    for i in range(len(counts))
]

plt.pie(
    counts.values,
    labels=counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Grade Distribution")
plt.legend(counts.index, title="Grades")

plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)

# HISTOGRAM

plt.figure(figsize=(8, 5))

plt.hist(
    df["Percentage"],
    bins=7,
    edgecolor="black",
    label="Students"
)

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.3)
plt.legend()

plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)

plt.show()
