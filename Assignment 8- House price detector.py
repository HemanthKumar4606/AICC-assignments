"""
Assignment Name: House Price Predictor
Description: Train a Linear Regression model, predict prices,
and test with new input.
"""

import numpy as np
from sklearn.linear_model import LinearRegression


def main():
    # Dataset (Area in sq.ft vs Price in lakhs)
    area = np.array([500, 800, 1000, 1200, 1500, 1800]).reshape(-1, 1)
    price = np.array([50, 80, 100, 120, 150, 180])

    # Create model
    model = LinearRegression()
    model.fit(area, price)

    print("--- Model Trained Successfully ---")

    # Predict using model
    predicted = model.predict(area)

    print("\n--- Predictions on Training Data ---")
    for a, p in zip(area, predicted):
        print(f"Area: {a[0]} sq.ft → Predicted Price: {p:.2f} lakhs")

    # Test with new input
    new_area = float(input("\nEnter house area (sq.ft) to predict price: "))
    new_prediction = model.predict([[new_area]])

    print(f"Estimated Price: {new_prediction[0]:.2f} lakhs")


if __name__ == "__main__":
    main()
