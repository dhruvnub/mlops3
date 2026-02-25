# train.py

import joblib
import numpy as np
from sklearn.linear_model import LinearRegression

def main():
    # Dummy dataset
    X = np.array([[1], [2], [3], [4], [5]])
    y = np.array([2, 4, 6, 8, 10])

    model = LinearRegression()
    model.fit(X, y)

    joblib.dump(model, "model.pkl")
    print("Model trained and saved successfully!")

if __name__ == "__main__":
    main()