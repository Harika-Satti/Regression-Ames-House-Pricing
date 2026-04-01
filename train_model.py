import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

# Load dataset
df = pd.read_csv(r"C:\Users\harik\OneDrive\Desktop\Regression_Flask\Regression-Ames Housing.csv")

# Rename columns to match HTML form names
df = df.rename(columns={
    "Overall Qual": "OverallQual",
    "Gr Liv Area": "GrLivArea",
    "Garage Cars": "GarageCars",
    "Total Bsmt SF": "TotalBsmtSF",
    "Full Bath": "FullBath",
    "Year Built": "YearBuilt"
})

# Select ONLY these 6 features
X = df[[
    "OverallQual",
    "GrLivArea",
    "GarageCars",
    "TotalBsmtSF",
    "FullBath",
    "YearBuilt"
]]

y = df["SalePrice"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train simple model (NO pipeline now)
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Save model
with open("best_house_price_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved successfully!")
