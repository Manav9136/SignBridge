import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

data = pd.read_csv("dataset/dataset.csv", header=None)

X = data.iloc[:, 1:]
y = data.iloc[:, 0]

model = RandomForestClassifier()

model.fit(X, y)

joblib.dump(model, "models/sign_model.pkl")

print("✅ Model trained successfully!")