# ❤️ Heart Disease Prediction using Machine Learning

A Machine Learning web application that predicts whether a patient is likely to have heart disease based on clinical parameters.

The project is built using Python, Scikit-Learn, Streamlit, and Support Vector Machine (SVM) classifier.

---

## 🚀 Live Features

- Interactive Streamlit web application
- Real-time heart disease prediction
- User-friendly interface
- Data preprocessing and feature engineering
- Trained using multiple Machine Learning algorithms
- Best-performing model (SVM) deployed

---

## 📊 Dataset

The dataset contains patient health information such as:

- Age
- Gender
- Resting Blood Pressure
- Cholesterol
- Fasting Blood Sugar
- Maximum Heart Rate
- Oldpeak
- Chest Pain Type
- Resting ECG
- ST Slope
- Exercise-Induced Angina

Target Variable:

- HeartDisease
  - 0 = No Heart Disease
  - 1 = Heart Disease

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Joblib
- Streamlit

---

## 🤖 Machine Learning Models Evaluated

| Model | Accuracy | F1 Score |
|---------|---------|---------|
| Logistic Regression | 85.33% | 87.08% |
| KNN | 86.96% | 88.57% |
| Naive Bayes | 86.41% | 88.04% |
| Decision Tree | 83.70% | 86.24% |
| Random Forest | 86.41% | 88.26% |
| AdaBoost | 85.33% | 87.08% |
| XGBoost | 78.26% | 79.38% |
| SVM | **87.50%** | **89.20%** |

### Selected Model

Support Vector Machine (SVM)

Accuracy: **87.50%**

F1 Score: **89.20%**

---

## 📁 Project Structure

```
Heart_Disease_Prediction/
│
├── app.py
├── heart_model.pkl
├── scaler.pkl
├── requirements.txt
├── README.md
└── notebook.ipynb
```

---

## ▶️ Run Locally

### Clone Repository

```bash
git clone https://github.com/Pallavi960/Heart_Disease_Prediction.git
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

---

## 📷 Application Preview

The user enters medical details such as age, cholesterol level, blood pressure, chest pain type, and ECG results. The application then predicts whether heart disease is likely to be present.

---

## 🎯 Future Improvements

- Probability score for prediction
- Model explainability using SHAP
- Improved UI design
- Deployment on Streamlit Cloud
- Integration with healthcare dashboards

---
