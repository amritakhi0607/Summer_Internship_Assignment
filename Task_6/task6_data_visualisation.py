import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------------
# Load Dataset
# -----------------------------------

df = pd.read_csv(r"D:\Summer Internship\Summer_Internship_Assignment\Task_5\cleaned_dataset.csv")

print("Dataset Loaded Successfully\n")


# -----------------------------------
# Display Column Names
# -----------------------------------

print(df.columns)


# ===================================
# 1. Histogram
# Distribution of Daily Screen Time
# ===================================

plt.figure(figsize=(8, 5))

plt.hist(df["daily_screen_time"])

plt.title("Distribution of Daily Screen Time")
plt.xlabel("Daily Screen Time")
plt.ylabel("Frequency")

plt.savefig("histogram_daily_screen_time.png")

plt.show()


import numpy as np


# ===================================
# Scatter Plot with Regression Line
# ===================================

sample_df = df.sample(1000, random_state=42)

plt.figure(figsize=(10,6))

plt.scatter(

    sample_df["deep_work_hours"],

    sample_df["productivity_score"],

    alpha=0.6,

    s=40,

    color="purple",

    label="Data Points"

)


# Regression Line

z = np.polyfit(

    sample_df["deep_work_hours"],

    sample_df["productivity_score"],

    1
)

p = np.poly1d(z)

plt.plot(

    sample_df["deep_work_hours"],

    p(sample_df["deep_work_hours"]),

    color="purple",

    linewidth=2,

    label="Regression Line"

)


plt.title("Deep Work Hours vs Productivity Score")

plt.xlabel("Deep Work Hours")

plt.ylabel("Productivity Score")

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.savefig("scatter_deepwork_productivity.png")

plt.show()

# ===================================
# 3. Bar Chart
# Average Burnout Risk by Work Mode
# ===================================

plt.figure(figsize=(8,5))

avg_burnout = df[["work_mode_Office", "work_mode_Remote"]].mean()

avg_burnout.plot(kind="bar", label="Burnout Risk")

plt.title("Average Burnout Risk by Work Mode")
plt.xlabel("Work Mode")
plt.ylabel("Average Value")

plt.legend()

plt.savefig("bar_burnout_workmode.png")

plt.show()

# ===================================
# 4. Boxplot
# Daily Screen Time Analysis
# ===================================

plt.figure(figsize=(8, 5))

sns.boxplot(x=df["daily_screen_time"])

plt.title("Boxplot of Daily Screen Time")

plt.savefig("boxplot_screen_time.png")

plt.show()


# ===================================
# 5. Feature Validation
# ===================================

correlation = df.corr(numeric_only=True)["productivity_score"]

print("\nFeature Correlation with Productivity Score:\n")

print(correlation.sort_values(ascending=False))


# # ===================================
# # 6. Heatmap with Important Features
# # ===================================

important_columns = [

    "deep_work_hours",

    "motivation_level",

    "sleep_hours",

    "stress_level",

    "mental_fatigue",

    "burnout_risk",

    "productivity_score"
]

plt.figure(figsize=(10,6))

correlation_matrix = df[important_columns].corr()

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    linewidths=0.5
)

plt.title("Important Feature Correlation Heatmap")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("heatmap.png")

plt.show()