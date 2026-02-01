"""
Flask backend API for Predictive Maintenance System
This script provides endpoints to make predictions using the trained model
"""

import os
import zipfile
import pandas as pd
import numpy as np
import joblib
from flask import Flask, request, jsonify
from flask_cors import CORS
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

app = Flask(__name__)
CORS(app)

# Global variables for the model
model = None
scaler = None
X_columns = None
model_accuracy = None

# Configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(BASE_DIR, "industry_data", "ai 2020.csv")
MODEL_PATH = os.path.join(BASE_DIR, "model", "maintenance_model.joblib")
SCALER_PATH = os.path.join(BASE_DIR, "model", "scaler.joblib")

def train_model():
    """Train the machine learning model"""
    global model, scaler, X_columns, model_accuracy
    
    print("Loading dataset...")
    data = pd.read_csv(DATASET_PATH)
    
    # Prepare features and target
    X = data.drop(["Machine failure", "UDI", "Product ID", "Type"], axis=1)
    y = data["Machine failure"]
    
    X_columns = X.columns.tolist()
    
    print(f"Features: {X_columns}")
    print(f"Dataset shape: {X.shape}")
    print(f"Failure cases: {y.sum()} out of {len(y)}")
    
    # Scale the features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42
    )
    
    # Train Random Forest
    print("Training Random Forest model...")
    model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    
    # Evaluate model
    y_pred = model.predict(X_test)
    model_accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    
    print(f"Model Accuracy: {model_accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1-Score: {f1:.4f}")
    
    # Save model and scaler
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)
    print(f"Model saved to {MODEL_PATH}")
    
    return {
        "accuracy": float(model_accuracy),
        "precision": float(precision),
        "recall": float(recall),
        "f1_score": float(f1)
    }

def load_model():
    """Load the trained model and scaler from disk"""
    global model, scaler, X_columns
    
    if os.path.exists(MODEL_PATH) and os.path.exists(SCALER_PATH):
        print("Loading saved model...")
        model = joblib.load(MODEL_PATH)
        scaler = joblib.load(SCALER_PATH)
        return True
    return False

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "model_loaded": model is not None,
        "model_accuracy": model_accuracy
    })

@app.route('/train', methods=['POST'])
def train():
    """Endpoint to train the model"""
    try:
        metrics = train_model()
        return jsonify({
            "status": "success",
            "message": "Model trained successfully",
            "metrics": metrics
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route('/predict', methods=['POST'])
def predict():
    """Endpoint to make predictions"""
    try:
        if model is None or scaler is None:
            return jsonify({
                "status": "error",
                "message": "Model not loaded. Please train the model first."
            }), 400
        
        data = request.json
        
        # Validate input
        if not isinstance(data, dict):
            return jsonify({
                "status": "error",
                "message": "Input must be a dictionary"
            }), 400
        
        # Extract values in the correct order
        input_values = []
        for col in X_columns:
            if col not in data:
                return jsonify({
                    "status": "error",
                    "message": f"Missing input feature: {col}"
                }), 400
            input_values.append(float(data[col]))
        
        # Make prediction
        input_array = np.array(input_values).reshape(1, -1)
        input_scaled = scaler.transform(input_array)
        prediction = model.predict(input_scaled)[0]
        probability = model.predict_proba(input_scaled)[0]
        
        result = {
            "prediction": int(prediction),
            "label": "Machine Failure Risk" if prediction == 1 else "Operating Normally",
            "confidence": float(max(probability)),
            "failure_probability": float(probability[1]),
            "normal_probability": float(probability[0]),
            "features_used": X_columns
        }
        
        return jsonify({
            "status": "success",
            "data": result
        })
    
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route('/features', methods=['GET'])
def get_features():
    """Get the list of input features"""
    if X_columns is None:
        return jsonify({
            "status": "error",
            "message": "Model not initialized"
        }), 400
    
    return jsonify({
        "status": "success",
        "features": X_columns,
        "feature_count": len(X_columns)
    })

@app.route('/model-info', methods=['GET'])
def model_info():
    """Get information about the trained model"""
    if model is None:
        return jsonify({
            "status": "error",
            "message": "Model not loaded"
        }), 400
    
    return jsonify({
        "status": "success",
        "model_type": "Random Forest Classifier",
        "n_estimators": model.n_estimators,
        "features": X_columns,
        "feature_count": len(X_columns),
        "accuracy": model_accuracy
    })

@app.route('/batch-predict', methods=['POST'])
def batch_predict():
    """Endpoint for batch predictions"""
    try:
        if model is None or scaler is None:
            return jsonify({
                "status": "error",
                "message": "Model not loaded. Please train the model first."
            }), 400
        
        data = request.json
        
        if not isinstance(data, list):
            return jsonify({
                "status": "error",
                "message": "Input must be a list of dictionaries"
            }), 400
        
        predictions = []
        for item in data:
            input_values = []
            for col in X_columns:
                if col not in item:
                    return jsonify({
                        "status": "error",
                        "message": f"Missing input feature: {col}"
                    }), 400
                input_values.append(float(item[col]))
            
            input_array = np.array(input_values).reshape(1, -1)
            input_scaled = scaler.transform(input_array)
            prediction = model.predict(input_scaled)[0]
            probability = model.predict_proba(input_scaled)[0]
            
            predictions.append({
                "prediction": int(prediction),
                "label": "Machine Failure Risk" if prediction == 1 else "Operating Normally",
                "confidence": float(max(probability)),
                "failure_probability": float(probability[1])
            })
        
        return jsonify({
            "status": "success",
            "predictions": predictions,
            "count": len(predictions)
        })
    
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

if __name__ == '__main__':
    # Initialize: extract dataset if needed and train or load model
    if not os.path.exists(DATASET_PATH):
        print("Extracting dataset...")
        zip_path = os.path.join(BASE_DIR, "industry.zip")
        extract_path = os.path.join(BASE_DIR, "industry_data")
        os.makedirs(extract_path, exist_ok=True)
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_path)
    
    # Load model or train if not exists
    if not load_model():
        print("Model not found. Training new model...")
        train_model()
    
    # Run Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
