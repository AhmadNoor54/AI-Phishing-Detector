# AI Powered Phishing Detector

A Machine Learning-based cybersecurity project that detects phishing emails by analyzing their content using Natural Language Processing (NLP) and a Linear Support Vector Machine (Linear SVM).

The system analyzes the subject and body of an email, performs text preprocessing, extracts textual features using TF-IDF, and predicts whether the email is **Phishing** or **Legitimate** through a Flask-based web application.

---

# Project Overview

Phishing is one of the most common cyberattacks used to steal sensitive information such as usernames, passwords, banking credentials, and personal data. Traditional rule-based filters often fail to detect newly crafted phishing emails.

This project applies Machine Learning to classify emails based on their textual content, allowing the system to recognize phishing attempts without relying solely on manually created rules.

---


## Model Performance Comparison

| Model | Accuracy | Precision | Recall | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 98.93% | 83.90% | 97.70% | 90.27% | 98.34% |
| Multinomial Naive Bayes | 98.37% | 82.24% | 86.84% | 84.48% | 92.92% |
| Random Forest | 98.98% | 96.55% | 82.89% | 89.20% | 91.37% |
| Linear Support Vector Machine | 99.61% | 96.37% | 96.05% | 96.21% | 97.93% |

### Selected Model

Linear Support Vector Machine (SVM) achieved the highest accuracy of **99.61%** and F1 Score of **96.21%** among the evaluated models.
