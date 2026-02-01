# Predictive Maintenance System

A complete **AI-powered predictive maintenance system** with 99.90% accuracy for detecting machine failures from sensor data.

## 🎯 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 14+
- pip & npm

### Start Backend (Terminal 1)
```bash
cd "c:\Users\mekal\OneDrive\Desktop\Predictive maintenance"
.venv\Scripts\activate
python backend_api.py
```
✅ API: http://localhost:5000

### Start Frontend (Terminal 2)
```bash
cd "c:\Users\mekal\OneDrive\Desktop\Predictive maintenance"
npm install  # (first time only)
npm start
```
✅ App: http://localhost:3000

## 📊 Model Performance
- **Accuracy**: 99.90% ⭐
- **Precision**: 100.00%
- **Recall**: 96.72%
- **F1-Score**: 98.33%

## 🔌 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | Health check |
| `/features` | GET | Get input features |
| `/model-info` | GET | Model information |
| `/predict` | POST | Single prediction |
| `/batch-predict` | POST | Batch predictions |
| `/train` | POST | Train new model |

### Example Prediction
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Air temperature [K]": 298.1,
    "Process temperature [K]": 308.6,
    "Rotational speed [rpm]": 1551,
    "Torque [Nm]": 42.8,
    "Tool wear [min]": 0,
    "TWF": 0,
    "HDF": 0,
    "PWF": 0,
    "OSF": 0,
    "RNF": 0
  }'
```

## 📁 Project Structure

```
├── backend_api.py          # Flask REST API
├── frontend_App.js         # React component
├── frontend_App.css        # Styling
├── save_model.py           # Model training
├── requirements.txt        # Python deps
├── package.json            # Node deps
├── model/                  # Trained models
├── industry_data/          # Dataset
├── docker-compose.yml      # Docker setup
└── README.md               # This file
```

## 🚀 Deployment

### Local
```bash
python backend_api.py  # Terminal 1
npm start              # Terminal 2
```

### Docker
```bash
docker-compose up --build
```

See `DEPLOYMENT.md` for cloud options (AWS, Heroku, Vercel, etc).

## 🛠 Installation

### Install Dependencies
```bash
# Python
pip install -r requirements.txt

# Node
npm install
```

## 📖 Documentation

- **START_HERE.md** - Begin here
- **INDEX.md** - Project ecosystem guide
- **PROJECT_SUMMARY.md** - Detailed architecture
- **DEPLOYMENT.md** - Deployment strategies
- **CHECKLIST.md** - Verification status

## ✨ Features

✅ Real-time predictions
✅ Confidence scoring
✅ Batch processing
✅ Model retraining
✅ Responsive UI
✅ Docker ready
✅ REST API
✅ Production grade

## 🎓 Technology

**Backend**: Flask + scikit-learn + Python  
**Frontend**: React + Axios + CSS3  
**ML**: Random Forest (100 trees)  
**Deployment**: Docker + Docker Compose

## 📊 Dataset

- **Size**: 10,000 industrial machine records
- **Features**: 10 sensor measurements
- **Target**: Machine failure (binary classification)
- **Imbalance**: 96.61% normal, 3.39% failures

## 🔐 Input Features

1. Air temperature [K]
2. Process temperature [K]
3. Rotational speed [rpm]
4. Torque [Nm]
5. Tool wear [min]
6. TWF (Tool Wear Failure)
7. HDF (Heat Dissipation Failure)
8. PWF (Power Failure)
9. OSF (Overstrain Failure)
10. RNF (Random Nonfatal Failure)

## 📈 Performance Metrics

- **Prediction Time**: <100ms
- **Batch Processing**: ~5ms per sample
- **Model Size**: 2.8 MB
- **Training Time**: ~0.5 seconds

## 🐛 Troubleshooting

**Q: Port 5000 already in use?**  
A: Kill process: `netstat -ano | findstr :5000`

**Q: Frontend can't connect to API?**  
A: Check backend is running and API_URL is set to http://localhost:5000

**Q: Dependencies not installing?**  
A: Upgrade pip: `pip install --upgrade pip`

## 📚 API Response Examples

### Prediction Response
```json
{
  "status": "success",
  "data": {
    "prediction": 0,
    "label": "Operating Normally",
    "confidence": 0.99,
    "failure_probability": 0.01,
    "normal_probability": 0.99
  }
}
```

### Model Info Response
```json
{
  "status": "success",
  "model_type": "Random Forest Classifier",
  "n_estimators": 100,
  "feature_count": 10,
  "accuracy": 0.9990
}
```

## 🚦 Quick Reference

| Task | Command |
|------|---------|
| Start backend | `python backend_api.py` |
| Start frontend | `npm start` |
| Install Python deps | `pip install -r requirements.txt` |
| Install Node deps | `npm install` |
| Train model | `python save_model.py` |
| Docker deploy | `docker-compose up --build` |
| Check API | `curl http://localhost:5000/health` |

## 📞 Support

- For setup issues: See **README.md**
- For deployment: See **DEPLOYMENT.md**
- For architecture: See **PROJECT_SUMMARY.md**
- For status: See **CHECKLIST.md**

## 📄 License

MIT License - Free for educational and commercial use

---

**Status**: 🟢 **PRODUCTION READY**  
**Version**: 1.0.0  
**Last Updated**: February 1, 2026

For detailed information, see **START_HERE.md**
