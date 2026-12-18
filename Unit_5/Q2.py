import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i}" for i in range(1, 21)],

    "Python": [80, 70, 90, 85, 60, 75, 88, 92, 65, 78,
               82, 73, 95, 68, 87, 79, 84, 91, 72, 86],

    "Maths": [75, 80, 85, 90, 65, 70, 88, 92, 60, 78,
              82, 73, 95, 68, 87, 79, 84, 91, 72, 86],

    "English": [85, 75, 80, 90, 70, 65, 88, 92, 60, 78,
                82, 73, 95, 68, 87, 79, 84, 91, 72, 86],

    "AI": [90, 80, 85, 95, 70, 75, 88, 92, 65, 78,
           82, 73, 95, 68, 87, 79, 84, 91, 72, 86],

    "Statistics": [80, 70, 90, 85, 60, 75, 88, 92, 65, 78,
                   82, 73, 95, 68, 87, 79, 84, 91, 72, 86]
}

df = pd.DataFrame(data)

subjects = ["Python", "Maths", "English", "AI", "Statistics"]

df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df["Total"] / 5

def grade(p):

    if p >= 90:
        return "A"

    elif p >= 80:
        return "B"

    elif p >= 70:
        return "C"

    elif p >= 60:
        return "D"

    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print(df)

# Bar Chart

average = df[subjects].mean()

average.plot(kind="bar")

plt.title("Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.grid()
plt.tight_layout()

plt.savefig("bar_chart.png", dpi=300)
plt.show()

# Pie Chart

df["Grade"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    explode=[0.1] + [0] * (df["Grade"].nunique()-1)
)

plt.title("Grade Distribution")
plt.ylabel("")

plt.savefig("pie_chart.png", dpi=300)
plt.show()

# Histogram

plt.hist(df["Percentage"], bins=8, edgecolor="black")

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Students")

plt.grid()
plt.savefig("histogram.png", dpi=300)
plt.show()
