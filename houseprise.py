import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# ==========================================
# 1. LOAD DATA
# ==========================================
print("Step 1: Loading California Housing Dataset...")
california = fetch_california_housing()
df = pd.DataFrame(california.data, columns=california.feature_names)
df['Price'] = california.target  # Target price in $100k units

# Show the first 5 rows in the terminal
print("\nDataset Preview:")
print(df.head())

# ==========================================
# 2. PREPARE DATA
# ==========================================
# X = Features (Income, House Age, etc.)
# y = Target (Price)
X = df.drop('Price', axis=1)
y = df['Price']

# Split: 80% for training, 20% for testing the model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ==========================================
# 3. TRAIN THE MODEL
# ==========================================
print("\nStep 2: Training the Random Forest model... (Please wait)")
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# ==========================================
# 4. EVALUATE PERFORMANCE
# ==========================================
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\n--- MODEL PERFORMANCE ---")
print(f"Mean Absolute Error: ${mae * 100000:.2f}")
print(f"R-squared Score: {r2:.4f} (1.0 is perfect)")

# ==========================================
# 5. PREDICT FOR A NEW HOUSE
# ==========================================
# Let's take one row from the test set as an example "new" house
sample_house = X_test.iloc[0:1]
prediction = model.predict(sample_house)
print(f"\nExample Prediction:")
print(f"Predicted Price: ${prediction[0] * 100000:.2f}")
print(f"Actual Price:    ${y_test.iloc[0] * 100000:.2f}")

# ==========================================
# 6. VISUALIZE RESULTS
# ==========================================
print("\nStep 3: Generating chart...")
plt.figure(figsize=(10, 6))
plt.scatter(y_test, y_pred, alpha=0.4, color='blue')
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
plt.xlabel('Actual Prices ($100k)')
plt.ylabel('Predicted Prices ($100k)')
plt.title('Actual vs Predicted House Prices')
plt.show()

print("\nAll done!")