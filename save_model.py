"""
Script to save the trained model from the notebook
"""

import os
import sys
import joblib
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Paths
BASE_DIR = r"c:\Users\mekal\OneDrive\Desktop\Predictive maintenance"
DATASET_PATH = os.path.join(BASE_DIR, "industry_data", "ai 2020.csv")
MODEL_DIR = os.path.join(BASE_DIR, "model")
MODEL_PATH = os.path.join(MODEL_DIR, "maintenance_model.joblib")
SCALER_PATH = os.path.join(MODEL_DIR, "scaler.joblib")

# Create model directory
os.makedirs(MODEL_DIR, exist_ok=True)

print("=" * 60)
print("Saving Trained Model")
print("=" * 60)

# Load data
print("\n1. Loading dataset...")
data = pd.read_csv(DATASET_PATH)
print(f"   ✓ Dataset loaded: {data.shape[0]} rows, {data.shape[1]} columns")

# Prepare features and target
print("\n2. Preparing features...")
X = data.drop(["Machine failure", "UDI", "Product ID", "Type"], axis=1)
y = data["Machine failure"]
print(f"   ✓ Features: {len(X.columns)} features selected")
print(f"   ✓ Target distribution: {y.sum()} failures out of {len(y)} records")

# Scale features
print("\n3. Scaling features...")
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
print(f"   ✓ Features scaled using StandardScaler")

# Train-test split
print("\n4. Splitting data (80/20)...")
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)
print(f"   ✓ Train set: {X_train.shape[0]} samples")
print(f"   ✓ Test set: {X_test.shape[0]} samples")

# Train model
print("\n5. Training Random Forest model...")
model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1, verbose=1)
model.fit(X_train, y_train)
print(f"   ✓ Model trained successfully")

# Evaluate
print("\n6. Evaluating model...")
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print(f"   ✓ Accuracy:  {accuracy:.4f} ({accuracy*100:.2f}%)")
print(f"   ✓ Precision: {precision:.4f} ({precision*100:.2f}%)")
print(f"   ✓ Recall:    {recall:.4f} ({recall*100:.2f}%)")
print(f"   ✓ F1-Score:  {f1:.4f}")

# Save model and scaler
print("\n7. Saving model and scaler...")
joblib.dump(model, MODEL_PATH)
joblib.dump(scaler, SCALER_PATH)
print(f"   ✓ Model saved to: {MODEL_PATH}")
print(f"   ✓ Scaler saved to: {SCALER_PATH}")

# Test loading
print("\n8. Testing model loading...")
loaded_model = joblib.load(MODEL_PATH)
loaded_scaler = joblib.load(SCALER_PATH)
test_pred = loaded_model.predict(X_test)
test_accuracy = accuracy_score(y_test, test_pred)
print(f"   ✓ Model loaded successfully")
print(f"   ✓ Verification accuracy: {test_accuracy:.4f}")

# Test prediction
print("\n9. Test prediction...")
sample = X.iloc[0:1]
sample_scaled = loaded_scaler.transform(sample)
sample_pred = loaded_model.predict(sample_scaled)[0]
sample_prob = loaded_model.predict_proba(sample_scaled)[0]
print(f"   ✓ Sample input: {sample.values[0][:3]}...")
print(f"   ✓ Prediction: {sample_pred} (label: {'Failure' if sample_pred == 1 else 'Normal'})")
print(f"   ✓ Probabilities: Normal={sample_prob[0]:.4f}, Failure={sample_prob[1]:.4f}")

print("\n" + "=" * 60)
print("✅ Model saved and ready for deployment!")
print("=" * 60)

# Save feature names for API
features_file = os.path.join(MODEL_DIR, "features.txt")
with open(features_file, 'w') as f:
    for feature in X.columns:
        f.write(feature + '\n')
print(f"\nFeatures list saved to: {features_file}")
