import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

np.random.seed(42)
data_size = 150

data = pd.DataFrame({
    "temperature": np.random.randint(5, 40, data_size),
    "humidity": np.random.randint(30, 90, data_size),
    "storage_days": np.random.randint(1, 10, data_size),
    "food_type": np.random.randint(0, 3, data_size)
})

def spoilage(row):
    if row["temperature"] > 30 or row["storage_days"] > 6:
        return 2
    elif row["temperature"] > 20:
        return 1
    else:
        return 0

data["condition"] = data.apply(spoilage, axis=1)

print("\nSample Data:\n", data.head())

X = data[["temperature", "humidity", "storage_days", "food_type"]]
y = data["condition"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("\nAccuracy:", accuracy_score(y_test, y_pred))

new_sample = np.array([[28, 70, 5, 1]])

prediction = model.predict(new_sample)[0]

labels = ["Fresh", "Moderate", "Spoiled"]

print("\nFood Condition Prediction:", labels[prediction])