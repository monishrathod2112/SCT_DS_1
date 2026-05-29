# ============================================
# SkillCraft Technology - Task 01
# Data Visualization using Python
# ============================================

# Import Required Libraries
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------
# Creating Sample Dataset
# --------------------------------------------

data = {
    "Gender": [
        "Male", "Female", "Male", "Female", "Male",
        "Female", "Male", "Female", "Male", "Female"
    ],

    "Age": [18, 22, 21, 19, 24, 20, 23, 22, 25, 21]
}

# Convert into DataFrame
df = pd.DataFrame(data)

# Display Dataset
print("\n========== SAMPLE DATASET ==========\n")
print(df)

# --------------------------------------------
# TASK 1 - Gender Distribution
# --------------------------------------------

gender_distribution = df["Gender"].value_counts()

plt.figure("Task 1", figsize=(7, 5))

gender_distribution.plot(
    kind='bar',
    color=['skyblue', 'lightcoral'],
    edgecolor='black'
)

plt.title("Gender Distribution", fontsize=16)
plt.xlabel("Gender", fontsize=12)
plt.ylabel("Count", fontsize=12)
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.show()

# --------------------------------------------
# TASK 2 - Age Distribution
# --------------------------------------------

plt.figure("Task 2", figsize=(7, 5))

plt.hist(
    df["Age"],
    bins=5,
    color='lightgreen',
    edgecolor='black'
)

plt.title("Age Distribution", fontsize=16)
plt.xlabel("Age", fontsize=12)
plt.ylabel("Frequency", fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.show()

# --------------------------------------------
# Project Completed
# --------------------------------------------

print("\n===================================")
print(" Task 01 Completed Successfully ")
print("===================================")