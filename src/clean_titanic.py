# Titanic Survival Prediction - Data Cleaning Project

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder, OneHotEncoder
import os

# Create output folders
os.makedirs("outputs/figures", exist_ok=True)

# 1. Load Dataset
df = pd.read_csv("../data/raw/train.csv")

print("First Five Rows:")
print(df.head())

# 2. Basic Statistics
print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

# 3. Check Missing Values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Save missing value report
df.isnull().sum().to_csv(
    "outputs/missing_values_before.csv"
)

# 4. Handle Missing Values

# Median Imputation
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Fare"] = df["Fare"].fillna(df["Fare"].median())

# Mode Imputation
df["Embarked"] = df["Embarked"].fillna(
    df["Embarked"].mode()[0]
)

# Remove Cabin column due to excessive missing values
df.drop(columns=["Cabin"], inplace=True)

# 5. Label Encoding for Sex
label_encoder = LabelEncoder()
df["Sex"] = label_encoder.fit_transform(df["Sex"])

# 6. One Hot Encoding for Embarked
encoder = OneHotEncoder(
    sparse_output=False,
    handle_unknown="ignore"
)

encoded = encoder.fit_transform(df[["Embarked"]])

encoded_df = pd.DataFrame(
    encoded,
    columns=encoder.get_feature_names_out(["Embarked"])
)

df = pd.concat(
    [df.drop(columns=["Embarked"]), encoded_df],
    axis=1
)

# 7. Visualize Age Distribution
plt.figure(figsize=(8, 5))

sns.histplot(df["Age"], bins=30, kde=True)

plt.title("Titanic Passenger Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Passengers")

plt.savefig("outputs/figures/age_distribution.png")
plt.close()

# 8. Check Missing Values After Cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

df.isnull().sum().to_csv(
    "outputs/missing_values_after.csv"
)

# 9. Export Cleaned Dataset
df.to_csv("outputs/titanic_cleaned.csv", index=False)

print("\nData Cleaning Completed Successfully!")
print("Cleaned dataset saved successfully.")
