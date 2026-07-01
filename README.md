# 🧠 Autism Prediction System

A Machine Learning-based web application that predicts autism traits using AQ-10 screening questionnaire responses and demographic information. The model is trained using classification algorithms and deployed through an interactive Streamlit interface for real-time predictions.

---

## 📌 Project Overview

Autism Spectrum Disorder (ASD) is a developmental condition that affects communication, behavior, and social interaction. Early screening can help identify individuals who may benefit from further clinical evaluation.

This project leverages Machine Learning techniques to analyze screening questionnaire responses and user information to predict the likelihood of autism traits.

---

## 🚀 Features

- AQ-10 screening questionnaire support
- Real-time autism trait prediction
- User-friendly Streamlit interface
- Machine Learning-based classification
- Data preprocessing and feature encoding
- Fast and interactive predictions

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Pickle / Joblib

---

## 📂 Project Structure

```text
Autism-Prediction-System/
│
├── app.py
├── best_model.pkl
├── encoders.pkl
├── requirements.txt
├── README.md
└── Autism_Prediction.ipynb
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/Autism-Prediction-System.git
cd Autism-Prediction-System
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

---

## 📊 Input Features

The model uses the following features:

- A1_Score
- A2_Score
- A3_Score
- A4_Score
- A5_Score
- A6_Score
- A7_Score
- A8_Score
- A9_Score
- A10_Score
- Age
- Gender
- Ethnicity
- Jaundice History
- Family Member with Autism
- Country of Residence
- Previous Screening App Usage
- Screening Score
- Relation

---

## 🎯 Prediction Output

The application provides one of the following results:

- ✅ No Autism Traits Detected
- ⚠️ Autism Traits Detected

---

## 🧪 Machine Learning Workflow

1. Data Collection
2. Data Preprocessing
3. Feature Encoding
4. Model Training
5. Hyperparameter Tuning
6. Model Evaluation
7. Model Deployment using Streamlit

---

## 📈 Future Enhancements

- Probability score visualization
- Model explainability using SHAP
- Advanced dashboard and analytics
- Cloud deployment
- Multi-language support

---

## ⚠️ Disclaimer

This application is intended for educational and research purposes only. The prediction results should not be considered a medical diagnosis. Users are advised to consult qualified healthcare professionals for proper evaluation and diagnosis.

---

## 👨‍💻 Author

**Aadith Ganesh**

Machine Learning | Data Science | AI Enthusiast

---
