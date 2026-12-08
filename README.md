🚢 Titanic Survival Prediction – Data Cleaning & EDA

Description of the Project

This project demonstrates data cleaning and exploratory data analysis using the Titanic passenger dataset.
The main goal is to identify missing values, clean incomplete data, encode categorical variables and visualize passenger age distribution using Python.

🎯 Objectives

- Load dataset using Pandas.
- Understand data using info() and describe().
- Handle missing values using median and mode imputation.
- Apply LabelEncoder and OneHotEncoder.
- Visualize age distribution.
- Export cleaned data into CSV format.

🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

📂 Project Structure

Titanic-Data-Cleaning-EDA/
│
├── src/
│   └── clean_titanic.py
│
├── requirements.txt
├── README.md
├── data/
└── outputs/

🔍 Implementation

1. Data Loading

Loaded the Titanic dataset using Pandas.

2. Data Inspection

Used info() and describe() to understand the dataset.

3. Missing Value Treatment

- Age: Median imputation.
- Fare: Median imputation.
- Embarked: Mode imputation.
- Cabin: Removed due to excessive missing values.

4. Categorical Encoding

- Sex: Label Encoding.
- Embarked: One-Hot Encoding.

5. Data Visualization

Created an age distribution histogram using Matplotlib and Seaborn.

6. Data Export

Saved the cleaned dataset as a CSV file.

⚙️ Installation

Install dependencies:

pip install -r requirements.txt

▶️ Run the Project

Place the Kaggle train.csv dataset in the project root directory.

Run:

python src/clean_titanic.py

📊 Expected Outputs

- Cleaned dataset.
- Missing value reports.
- Age distribution chart.

📚 Learning Outcomes

- Data preprocessing.
- Missing value handling.
- Feature encoding.
- Exploratory Data Analysis.
- Python programming.

 Author
Ishra Mehak J

AIML Student | Aspiring AI & Machine Learning Engineer

 Thank you for visiting my project!
