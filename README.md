# 💳 Credit Card Fraud Detection Using Artificial Neural Network (ANN)

## 📌 Project Overview

Credit card fraud is one of the biggest challenges in the banking and financial industry. Fraudulent transactions cause huge financial losses and reduce customer trust.

This project uses an **Artificial Neural Network (ANN)** to detect fraudulent credit card transactions based on customer and transaction details. The model is trained on historical transaction data and predicts whether a transaction is **Fraudulent** or **Safe**.

The project also includes a **Flask Web Application** where users can enter transaction details and receive an instant fraud prediction.

---

# 🎯 Project Objective

The main objectives of this project are:

- Detect fraudulent credit card transactions using Deep Learning.
- Build a reliable ANN model for binary classification.
- Handle highly imbalanced fraud data using SMOTE.
- Deploy the trained model through a Flask web application.
- Help financial institutions identify suspicious transactions in real time.

---

# 🚀 Why This Project Stands Out

Unlike traditional machine learning projects, this project combines:

- Deep Learning using Artificial Neural Networks
- Data Preprocessing and Feature Engineering
- Handling Imbalanced Data using SMOTE
- Model Evaluation using multiple performance metrics
- Real-time prediction through Flask Deployment

Instead of relying only on Accuracy, this project evaluates the model using:

- Precision
- Recall
- F1-Score
- ROC-AUC Score

This provides a much more reliable fraud detection system.

---

# 📂 Dataset Information

The dataset contains customer and transaction information such as:

- Credit Card Number
- Transaction Amount
- Merchant Category
- Gender
- Job
- City Population
- Transaction Time
- Transaction Day
- Transaction Month
- Fraud Label

Target Variable:

**is_fraud**

- 0 → Genuine Transaction
- 1 → Fraudulent Transaction

---

# ⚙️ Data Preprocessing

The following preprocessing steps were performed:

- Removed unnecessary columns
- Converted transaction date into useful features
  - Transaction Hour
  - Transaction Day
  - Transaction Month
- Applied Label Encoding for categorical variables
- Applied One-Hot Encoding for merchant categories
- Standardized numerical features using StandardScaler
- Split data into Training and Testing sets
- Applied SMOTE to balance the training dataset

---

# 🧠 Artificial Neural Network Architecture

The ANN model consists of:

- Input Layer
- Dense Layer (64 neurons, ReLU)
- Batch Normalization
- Dropout (0.3)
- Dense Layer (32 neurons, ReLU)
- Batch Normalization
- Dropout (0.2)
- Dense Layer (16 neurons, ReLU)
- Output Layer (Sigmoid)

---

# 📊 Model Performance

### Test Results

| Metric | Score |
|---------|-------|
| Accuracy | **98.34%** |
| Precision | **62.77%** |
| Recall | **92.19%** |
| F1-Score | **75%** |
| ROC-AUC | **96.29%** |

The model successfully identifies most fraudulent transactions while maintaining excellent overall performance.

---

# 📈 Visualizations

The project includes:

- Fraud Distribution
- Before & After SMOTE Comparison
- Training Accuracy Curve
- Validation Accuracy Curve
- Training Loss Curve
- Validation Loss Curve
- Confusion Matrix
- ROC Curve

---

# 🌐 Flask Web Application

The project includes a simple Flask-based web application where users can:

- Enter transaction details
- Predict whether the transaction is Fraud or Safe
- View Fraud Probability
- Get instant prediction results

---

# 🛠️ Technologies Used

## Programming Language

- Python

## Libraries

- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- TensorFlow
- Keras
- Imbalanced-learn (SMOTE)
- Joblib
- Flask

---

# 💡 Future Improvements

The project can be enhanced by:

- Training on larger real-world datasets
- Adding transaction location features
- Using XGBoost and LightGBM for comparison
- Hyperparameter tuning
- Threshold optimization for better precision
- Real-time API integration
- Explainable AI (SHAP/LIME) for prediction transparency
- Cloud deployment using Render or AWS

---

# 📌 Key Learning Outcomes

Through this project, I learned:

- Data preprocessing techniques
- Feature engineering
- Handling imbalanced datasets using SMOTE
- Building Deep Learning models using TensorFlow and Keras
- Evaluating binary classification models
- Deploying ANN models with Flask
- Saving and loading trained models for production use

---

# ⭐ Results Summary

This project demonstrates an end-to-end Deep Learning pipeline, starting from data preprocessing and feature engineering to ANN model training, evaluation, and deployment using Flask.

The model achieved:

- ✅ 98.34% Accuracy
- ✅ 92.19% Recall
- ✅ 96.29% ROC-AUC

making it suitable for detecting suspicious credit card transactions efficiently.


