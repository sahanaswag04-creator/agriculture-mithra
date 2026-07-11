# 🌾 Agriculture Mithra

> **AI-powered crop recommendation, yield prediction & farm advisory platform for Indian farmers**

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110-green?logo=fastapi)](https://fastapi.tiangolo.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32-red?logo=streamlit)](https://streamlit.io)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.4-orange)](https://scikit-learn.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

---

## 🗂️ Project Architecture

```
User (Farmer UI)
        ↓
Frontend (Streamlit — app/app.py)
        ↓
Backend API (FastAPI — api/main.py)
        ↓
ML Models (src/models/)
        ↓
Database + External APIs (SQLite, OpenWeatherMap, Agmarknet)
```

---

## 📁 Folder Structure

```
agriculture-mithra/
│
├── data/
│   ├── raw/                        ← Original CSV datasets
│   ├── processed/                  ← Cleaned & feature-engineered data
│   └── external/                   ← JSON files (govt schemes, etc.)
│
├── notebooks/
│   └── EDA.ipynb                   ← Exploratory Data Analysis
│
├── src/
│   ├── data/
│   │   ├── data_ingestion.py       ← CSV, SQLite, Weather & Price API loaders
│   │   └── preprocessing.py       ← Cleaning, imputation, encoding, scaling
│   │
│   ├── features/
│   │   └── feature_engineering.py ← NPK ratios, climate features, interactions
│   │
│   ├── models/
│   │   ├── train_model.py          ← Train crop & yield models
│   │   ├── predict.py              ← Inference layer (crop, yield, advisory)
│   │   └── evaluate.py            ← Metrics, confusion matrix, learning curves
│   │
│   └── utils/
│       └── helper.py              ← Logging, crop metadata, unit conversions
│
├── api/
│   └── main.py                    ← FastAPI REST backend (all endpoints)
│
├── app/
│   └── app.py                     ← Streamlit farmer-facing UI
│
├── models/                        ← Saved model artefacts (.pkl files)
│   ├── crop_model.pkl
│   ├── yield_model.pkl
│   ├── scaler.pkl
│   └── label_encoder.pkl
│
├── config/
│   └── config.yaml                ← Project-wide configuration
│
├── docker/
│   └── supervisord.conf           ← Multi-process Docker config
│
├── requirements.txt
├── Dockerfile
├── README.md
└── .gitignore
```

---

## ⚡ Quick Start

### 1. Clone & Setup

```bash
git clone https://github.com/your-org/agriculture-mithra.git
cd agriculture-mithra
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Download Datasets

Place the following CSVs in `data/raw/`:

| File | Source |
|------|--------|
| `crop_recommendation.csv` | [Kaggle](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset) |
| `crop_yield.csv` | [Kaggle](https://www.kaggle.com/datasets/abhinand05/crop-production-in-india) |

### 3. Train Models

```bash
# Train both models
python src/models/train_model.py

# Train only crop model
python src/models/train_model.py --model crop

# Train with hyperparameter tuning
python src/models/train_model.py --tune
```

### 4. Start the API

```bash
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
# Docs: http://localhost:8000/docs
```

### 5. Launch the UI

```bash
streamlit run app/app.py
# Opens: http://localhost:8501
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET  | `/` | Health check |
| POST | `/predict/crop` | Crop recommendation |
| POST | `/predict/yield` | Yield prediction |
| POST | `/advisory/fertilizer` | Fertilizer advisory |
| POST | `/advisory/irrigation` | Irrigation planning |
| GET  | `/weather/{city}` | Current weather |
| GET  | `/prices/{commodity}` | Mandi prices |
| GET  | `/schemes` | Government schemes |
| GET  | `/crops` | Supported crops list |
| GET  | `/metrics/crop` | Crop model metrics |
| GET  | `/metrics/yield` | Yield model metrics |

### Example: Crop Recommendation

```bash
curl -X POST http://localhost:8000/predict/crop \
  -H "Content-Type: application/json" \
  -d '{"N":90,"P":42,"K":43,"temperature":21,"humidity":82,"ph":6.5,"rainfall":202,"top_n":3}'
```

**Response:**
```json
{
  "status": "success",
  "recommendations": [
    {"rank": 1, "crop": "rice",   "confidence": 94.5},
    {"rank": 2, "crop": "maize",  "confidence": 3.2},
    {"rank": 3, "crop": "cotton", "confidence": 1.1}
  ]
}
```

---

## 🐳 Docker

```bash
# Build
docker build -t agriculture-mithra .

# Run (both API + UI)
docker run -p 8000:8000 -p 8501:8501 \
  -e OPENWEATHER_API_KEY=your_key \
  agriculture-mithra
```

---

## 🌡️ Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENWEATHER_API_KEY` | OpenWeatherMap API key | For weather features |
| `AGMARKNET_API_KEY` | data.gov.in API key | For mandi prices |
| `API_BASE_URL` | FastAPI base URL for Streamlit | Default: `http://localhost:8000` |

---

## 📊 Model Performance

| Model | Algorithm | Metric | Score |
|-------|-----------|--------|-------|
| Crop Recommendation | Random Forest (200 trees) | Accuracy | **~98%** |
| Yield Prediction | Gradient Boosting | R² | **~0.85** |

---

## 🌾 Supported Crops (25)

Rice, Wheat, Maize, Chickpea, Kidney Beans, Pigeon Peas, Moth Beans,
Mung Bean, Black Gram, Lentil, Pomegranate, Banana, Mango, Grapes,
Watermelon, Muskmelon, Apple, Orange, Papaya, Coconut, Cotton, Jute,
Coffee, Sugarcane, Tobacco

---

## 🤝 Contributing

1. Fork the repo
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Commit: `git commit -m "Add my feature"`
4. Push & open a Pull Request

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgements

- Crop Recommendation Dataset — Atharva Ingle (Kaggle)
- Crop Production Dataset — Government of India, data.gov.in
- OpenWeatherMap API
- scikit-learn, FastAPI, Streamlit communities
