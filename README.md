# Food Waste Prediction System
### AI/ML Internship Project — College Submission Package

---

## Project Introduction

The **Food Waste Prediction System** is a machine learning web application that
predicts the amount of food (in kilograms) that will be wasted in a food service
setting. The system takes operational inputs such as number of customers, food
prepared, day of week, temperature, and food category, and returns a prediction
using a trained Linear Regression model served through a Flask web API with an
HTML/CSS/JavaScript dashboard frontend.

---

## Project Details

| Field              | Value                          |
|--------------------|-------------------------------|
| Project Title      | Food Waste Prediction System  |
| Domain             | Machine Learning / AI         |
| Language           | Python 3.10                   |
| Backend Framework  | Flask                         |
| Frontend           | HTML, CSS, JavaScript         |
| Streamlit UI       | streamlit_app.py              |
| ML Algorithm       | Linear Regression (best model)|
| Also Trained       | Decision Tree Regressor       |
| Dataset            | food_waste.csv (1,000 rows)   |
| Model R² Score     | 0.5242                        |
| Model MAE          | 8.5514 kg                     |
| Model RMSE         | 10.5858 kg                    |

---

## Features

- Predict food waste in kg from 7 input features
- Green-themed responsive web dashboard
- REST API endpoint (`POST /predict`)
- Streamlit alternative UI (`streamlit_app.py`)
- Complete sklearn preprocessing pipeline (imputation + scaling + encoding)
- Model comparison (Linear Regression vs Decision Tree)
- Charts: waste by category, waste by day of week, model comparison

---

## Folder Structure

```
Food_Waste_Prediction/
├── dataset/
│   └── food_waste.csv          # Original dataset — 1,000 rows × 9 columns
├── models/
│   └── best_pipeline.pkl       # Trained sklearn Pipeline (saved with Joblib)
├── templates/
│   └── index.html              # Flask HTML dashboard (green theme)
├── FINAL_SUBMISSION/           # This folder — submission deliverables
│   ├── README.md               # This file
│   ├── Project_Report.docx     # Full project report
│   ├── Presentation.pptx       # 15-slide presentation
│   ├── System_Diagrams.html    # Architecture + DFD + workflow diagrams
│   ├── Testing_Document.docx   # Test cases document
│   ├── Viva_Questions.docx     # 25 viva Q&A
│   └── Project_Summary.docx    # One-page summary
├── app.py                      # Flask backend
├── train_model.py              # ML training script
├── streamlit_app.py            # Streamlit alternative UI
├── eda.py                      # Exploratory Data Analysis script
├── requirements.txt            # Python dependencies
└── README.md                   # Main project readme
```

---

## Installation Steps

### 1. Clone or download the project folder

### 2. Create and activate a virtual environment (recommended)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install all dependencies
```bash
pip install -r requirements.txt
```

### 4. Train the model
```bash
python train_model.py
```
This creates `models/best_pipeline.pkl`.

### 5. Run the Flask web app
```bash
python app.py
```
Open: http://localhost:5000

### 6. (Optional) Run the Streamlit UI
```bash
streamlit run streamlit_app.py
```
Open: http://localhost:8501

---

## Dataset Information

| Column                 | Type        | Description                              |
|------------------------|-------------|------------------------------------------|
| Number_of_Customers    | Integer     | Customers served that day                |
| Food_Prepared_kg       | Float       | Kilograms of food prepared               |
| Food_Consumed_kg       | Float       | Kilograms consumed (excluded — leakage)  |
| Food_Category          | Categorical | Bakery / Buffet / Catering / Fast Food / Fine Dining |
| Day_of_Week            | Categorical | Monday through Sunday                    |
| Holiday_Event          | Binary(0/1) | 1 = holiday or special event             |
| Previous_Food_Waste_kg | Float       | Previous day's food waste in kg          |
| Temperature_C          | Float       | Ambient temperature in °C                |
| **Food_Waste_kg**      | **Float**   | **Target — food wasted in kg**           |

---

## Dependencies

| Package      | Version    | Purpose                        |
|--------------|------------|-------------------------------|
| flask        | >=2.3.0    | Web framework / REST API       |
| pandas       | >=2.0.0    | Data loading and manipulation  |
| scikit-learn | >=1.3.0    | ML models and preprocessing    |
| numpy        | >=1.24.0   | Numerical operations           |
| joblib       | >=1.3.0    | Model serialisation            |
| streamlit    | >=1.32.0   | Alternative Streamlit UI       |
