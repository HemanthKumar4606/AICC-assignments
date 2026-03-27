"""
Assignment Name: Customer Segmentation
Description: Perform K-Means clustering on a mall dataset
and describe customer groups.
"""

import pandas as pd
from sklearn.cluster import KMeans


def main():
    # Sample dataset (can replace with CSV later)
    data = {
        "Annual Income": [15, 16, 17, 18, 60, 62, 64, 65, 25, 27, 29, 30],
        "Spending Score": [39, 40, 42, 43, 80, 82, 85, 87, 60, 62, 65, 68]
    }

    df = pd.DataFrame(data)

    print("\n--- Dataset ---")
    print(df)

    # Selecting features
    X = df[["Annual Income", "Spending Score"]]

    # K-Means model
    kmeans = KMeans(n_clusters=3, random_state=42)
    df["Cluster"] = kmeans.fit_predict(X)

    print("\n--- Clustered Data ---")
    print(df)

    # Group description
    print("\n--- Customer Segments ---")
    print("Cluster 0: Low income, low spending → Budget customers")
    print("Cluster 1: High income, high spending → Premium customers")
    print("Cluster 2: Medium income, medium spending → Regular customers")


if __name__ == "__main__":
    main()
