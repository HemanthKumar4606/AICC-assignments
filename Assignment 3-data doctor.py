"""
Assignment Name: Data Doctor
Description: Clean a dataset by handling missing values, removing duplicates,
standardizing text, and explain why cleaning matters.
"""

import pandas as pd


def main():
    # Sample dataset (you can replace with CSV file if needed)
    data = {
        "Name": ["Alice", "bob", "ALICE", None, "Charlie", "bob"],
        "Age": [20, 21, 20, 22, None, 21],
        "City": ["Delhi", "mumbai", "Delhi", "Chennai", "Bangalore", "mumbai"]
    }

    df = pd.DataFrame(data)

    print("\n--- Original Dataset ---")
    print(df)

    # 1. Handle missing values
    df["Name"].fillna("Unknown", inplace=True)
    df["Age"].fillna(df["Age"].mean(), inplace=True)

    # 2. Remove duplicates
    df.drop_duplicates(inplace=True)

    # 3. Standardize text (convert to lowercase)
    df["Name"] = df["Name"].str.lower()
    df["City"] = df["City"].str.lower()

    print("\n--- Cleaned Dataset ---")
    print(df)

    # Explanation
    print("\n--- Why Data Cleaning Matters ---")
    print("1. Missing values can lead to incorrect analysis or errors.")
    print("2. Duplicate data can bias results and reduce accuracy.")
    print("3. Standardizing text ensures consistency in data.")
    print("4. Clean data improves machine learning model performance.")
    print("5. It helps in better visualization and decision making.")


if __name__ == "__main__":
    main()
