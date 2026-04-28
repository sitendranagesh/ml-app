import numpy as np
from sklearn.linear_model import LinearRegression

import joblib
import os

# data -> square feet area, number of bedrooms, age in years
X = np.array(
    [
        [1500, 3, 10],
        [2000, 4, 5],
        [1200, 2,  20],
        [3000, 5, 2],
        [1800, 3, 8]
    ]
)

# price
y = np.array([ 300, 450, 200, 750, 380])

# Train the regression model
model = LinearRegression()
model.fit(X, y)

# save the model on disc
os.makedirs("app/ml", exist_ok=True)
model_path = "app/ml/model.pkl"

joblib.dump(model, model_path)