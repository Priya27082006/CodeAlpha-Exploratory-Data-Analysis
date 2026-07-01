import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("books_dataset.csv")

print("Dataset Loaded Successfully")

print("\n========== Meaningful Questions ==========")

questions = [
    "1. How many books are in the dataset?",
    "2. What are the column names?",
    "3. What are the data types?",
    "4. Are there any missing values?",
    "5. Are duplicate records present?",
    "6. Which author has the most books?",
    "7. Which genre appears most frequently?",
    "8. Are there any outliers?",
    "9. Is there any relationship between Price and Rating?",
    "10. Is the dataset ready for analysis?"
]

for question in questions:
    print(question)

    print("\n========== First 5 Rows ==========")
print(df.head())

print("\n========== Last 5 Rows ==========")
print(df.tail())

print("\n========== Shape ==========")
print(df.shape)

print("\n========== Columns ==========")
print(df.columns)

print("\n========== Data Types ==========")
print(df.dtypes)

print("\n========== Dataset Info ==========")
df.info()

print("\n========== Summary Statistics ==========")
print(df.describe(include="all"))

print("\n========== Missing Values ==========")
print(df.isnull().sum())

print("\n========== Duplicate Records ==========")
print(df.duplicated().sum())

print("\n========== Categorical Columns ==========")

for column in df.select_dtypes(include="object").columns:
    print("\n", column)
    print(df[column].value_counts())

    print("\n========== Numerical Columns ==========")

for column in df.select_dtypes(include=["int64", "float64"]).columns:
    print("\n", column)
    print(df[column].describe())

    print("\n========== Hypothesis ==========")

print("Hypothesis 1: Higher ratings may have higher prices.")
print("Hypothesis 2: Some genres are more common.")
print("Hypothesis 3: Some authors publish more books.")

numeric_columns = df.select_dtypes(include=["int64", "float64"]).columns

for column in numeric_columns:
    plt.figure(figsize=(6,4))
    plt.hist(df[column], bins=10)
    plt.title(column)
    plt.xlabel(column)
    plt.ylabel("Frequency")
    plt.show()

    for column in df.select_dtypes(include="object").columns:
     plt.figure(figsize=(8,5))
    df[column].value_counts().head(10).plot(kind="bar")
    plt.title(column)
    plt.show()

    if len(numeric_columns) >= 2:

     plt.figure(figsize=(6,5))

    plt.scatter(df[numeric_columns[0]], df[numeric_columns[1]])

    plt.xlabel(numeric_columns[0])

    plt.ylabel(numeric_columns[1])

    plt.show()
for column in numeric_columns:

    plt.figure(figsize=(5,5))

    plt.boxplot(df[column].dropna())

    plt.title(column)

    plt.show()

    print("\n========== Outliers ==========")

for column in numeric_columns:

    Q1 = df[column].quantile(0.25)

    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR

    upper = Q3 + 1.5 * IQR

    outliers = df[(df[column] < lower) | (df[column] > upper)]

    print(column, ":", len(outliers))

    print("\n========== Conclusion ==========")

print("Dataset explored successfully.")
print("Variables and data types identified.")
print("Missing values checked.")
print("Duplicate records checked.")
print("Patterns and trends identified.")
print("Outliers detected.")
print("Dataset is ready for further analysis.")