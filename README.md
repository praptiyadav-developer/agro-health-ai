# 🌿 Agro-Health AI Assistant

An AI-powered Streamlit web application combining **Human Disease Prediction** and **Crop Disease Detection**.

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the app
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 📁 Project Structure

```
agro_health_app/
├── app.py              # Main Streamlit app & navigation
├── disease_model.py    # Human disease ML model (Random Forest)
├── crop_model.py       # Crop disease detector (image analysis)
├── data_store.py       # Prediction history & CSV export
├── ui_components.py    # Page renderers & CSS styling
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

---

## 🩺 Module 1: Human Disease Prediction

- Select symptoms from **50+ options** across 6 categories
- **Random Forest classifier** trained on symptom-disease data
- Predicts from **15 disease categories** including Flu, Dengue, Diabetes, etc.
- Shows confidence score, top 3 predictions, precautions, and recommendations
- Medical disclaimer prominently displayed

## 🌱 Module 2: Crop Disease Detection

- Upload a leaf image (JPG/PNG/WEBP)
- Image analysis using color/texture feature extraction
- Detects **12 crop diseases** across 7 crop types
- Displays disease description, treatment steps, and prevention measures
- Color channel visualization for uploaded images

## 📊 Dashboard Features

- Real-time prediction statistics
- Pie & bar charts (Plotly)
- Full prediction history table
- **CSV download** of all predictions
- Session-level stats in sidebar

---

## ⚠️ Disclaimer

This application is for **educational purposes only** and does not provide medical or agricultural advice. Always consult qualified professionals for health and crop management decisions.

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| UI Framework | Streamlit |
| ML Model | Random Forest (scikit-learn) |
| Image Analysis | PIL + NumPy |
| Charts | Plotly Express |
| Data | Pandas |
