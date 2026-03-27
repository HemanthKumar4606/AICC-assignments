"""
Assignment Name: Build Your First Dataset
Description: Create a dataset (study hours vs marks),
identify features & labels, and predict relationship.
"""

import pandas as pd


def main():
    # Creating dataset
    data = {
        "Study Hours": [1, 2, 3, 4, 5, 6, 7, 8],
        "Marks": [30, 35, 40, 50, 55, 65, 70, 80]
    }

    df = pd.DataFrame(data)

    # Display dataset
    print("\n--- Dataset ---")
    print(df)

    # Features and Labels
    X = df[["Study Hours"]]   # Feature
    y = df["Marks"]           # Label

    print("\n--- Features (X) ---")
    print(X)

    print("\n--- Labels (y) ---")
    print(y)

    # Relationship insight
    print("\n--- Relationship Insight ---")
    print("As study hours increase, marks also increase.")
    print("This shows a positive linear relationship between study hours and marks.")
    print("This dataset can be used for linear regression prediction.")


if __name__ == "__main__":
    main()
