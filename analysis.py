import pandas as pd
import matplotlib.pyplot as plt

# 1️⃣ Load dataset
df = pd.read_csv("survey_dataset.csv")

# 2️⃣ Data Cleaning
print("Missing values before cleaning:\n", df.isnull().sum())
df.dropna(inplace=True)          # Remove rows with any nulls
df.drop_duplicates(inplace=True) # Remove duplicate rows

# Save the cleaned dataset
df.to_csv("survey_dataset_clean.csv", index=False)

# 3️⃣ Basic Analysis
avg_satisfaction = df["Satisfaction_Score"].mean()
recommend_pct = df["Would_Recommend"].value_counts(normalize=True) * 100
top_country = df.groupby("Country")["Satisfaction_Score"].mean().idxmax()

print(f"Average Satisfaction: {avg_satisfaction:.2f}")
print("Recommend %:\n", recommend_pct)
print("Top Country by Satisfaction:", top_country)

# 4️⃣ Visualizations
# Distribution of Satisfaction Scores
df["Satisfaction_Score"].hist()
plt.title("Distribution of Satisfaction Scores")
plt.xlabel("Score (1-10)")
plt.ylabel("Frequency")
plt.savefig("satisfaction_distribution.png")
plt.close()

# Average Satisfaction by Country
df.groupby("Country")["Satisfaction_Score"].mean().plot(kind="bar")
plt.title("Average Satisfaction by Country")
plt.ylabel("Score")
plt.tight_layout()
plt.savefig("satisfaction_by_country.png")
plt.close()




