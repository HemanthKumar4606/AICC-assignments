"""
Assignment Name: Dataset Detective
Description: Load a dataset, display top rows, find highest value column,
count missing values, and share 5 insights.
"""

import pandas as pd


def main():
    # Load dataset (make sure CSV file is in same folder)
    file_name = "data.csv"   # change if needed
    df = pd.read_csv(file_name)

    # Display top rows
    print("\n--- Top 5 Rows ---")
    print(df.head())

    # Find highest value column (numeric only)
    numeric_cols = df.select_dtypes(include='number')
    max_values = numeric_cols.max()

    highest_column = max_values.idxmax()
    highest_value = max_values.max()

    print("\n--- Highest Value Column ---")
    print(f"{highest_column} has highest value: {highest_value}")

    # Count missing values
    print("\n--- Missing Values ---")
    print(df.isnull().sum())

    # Insights
    print("\n--- Insights ---")
    print("1. Dataset contains", df.shape[0], "rows and", df.shape[1], "columns.")
    print("2. Numeric columns analyzed for maximum values.")
    print("3. Missing values detected using isnull().")
    print("4. Highest value helps identify extreme data points.")
    print("5. Head() gives quick preview of dataset structure.")


if __name__ == "__main__":
    main()
