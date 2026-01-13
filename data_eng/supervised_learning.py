# Supervised Learning
# Regression predicts numerical values (continuous output)

import pandas as pd                 # pip install pandas
import numpy as np                  # pip install numpy
import matplotlib.pyplot as plt     # pip install matplotlib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# -------------------------------------------------
# Load dataset
# -------------------------------------------------
data = pd.read_csv("sl.csv")

# Data overview
print("First 5 records:")
print(data.head())
print("\nDataset shape (rows, columns):")
print(data.shape)

# -------------------------------------------------
# Independent (X) and Dependent (y) variables
# Predicting GPA based on SAT score
# -------------------------------------------------
X = data[["SAT"]]    # Independent variable
y = data[["GPA"]]    # Dependent variable

# -------------------------------------------------
# Split data into training and testing sets
# -------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=0
)

# -------------------------------------------------
# Train Linear Regression model
# -------------------------------------------------
model = LinearRegression()
model.fit(X_train, y_train)

# -------------------------------------------------
# Predictions
# -------------------------------------------------
y_train_pred = model.predict(X_train)
y_test_pred = model.predict(X_test)

# -------------------------------------------------
# Visualizing the Training set results
# -------------------------------------------------
plt.scatter(X_train, y_train, color="blue")
plt.plot(X_train, y_train_pred, color="red")
plt.title("GPA vs SAT (Training Dataset)")
plt.xlabel("SAT Score")
plt.ylabel("GPA")
plt.savefig("train_plot.png")   # Save plot
plt.close()

# -------------------------------------------------
# Visualizing the Test set results
# -------------------------------------------------
plt.scatter(X_test, y_test, color="blue")
plt.plot(X_test, y_test_pred, color="red")
plt.title("GPA vs SAT (Test Dataset)")
plt.xlabel("SAT Score")
plt.ylabel("GPA")
plt.savefig("test_plot.png")    # Save plot
plt.close()

# -------------------------------------------------
# Model evaluation
# -------------------------------------------------
r2_score = model.score(X_test, y_test)
print("\nModel Accuracy (R² score):", r2_score)

# -------------------------------------------------
# Model parameters
# -------------------------------------------------
print("\nModel Equation:")
print(f"GPA = {model.coef_[0][0]:.4f} * SAT + {model.intercept_[0]:.4f}")
