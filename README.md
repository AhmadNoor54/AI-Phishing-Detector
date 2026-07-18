# 🛡️ AI Powered Phishing Detector

A Machine Learning-based cybersecurity project that detects phishing emails by analyzing their content using Natural Language Processing (NLP) and a Linear Support Vector Machine (Linear SVM).

This project was developed to demonstrate the application of Artificial Intelligence and Machine Learning in cybersecurity for phishing email detection. The system analyzes the subject and body of an email, performs text preprocessing, extracts textual features using TF-IDF, and predicts whether the email is **Phishing** or **Legitimate** through a Flask-based web application.

---

# Project Overview

Phishing is one of the most common cyberattacks used to steal sensitive information such as usernames, passwords, banking credentials, and personal data. Traditional rule-based filters often fail to detect newly crafted phishing emails.

This project applies Machine Learning to classify emails based on their textual content, allowing the system to recognize phishing attempts without relying solely on manually created rules.

---

# Features

* Detects phishing and legitimate emails
* Machine Learning-based classification
* Natural Language Processing (NLP)
* Automatic text preprocessing
* TF-IDF feature extraction
* Linear SVM classifier
* Confidence score generation
* Modern Flask web interface
* Responsive Bootstrap UI
* Cybersecurity-themed design

---

# Project Architecture

```text
                    Email Subject + Body
                             │
                             ▼
                    Text Preprocessing
                             │
                             ▼
                  TF-IDF Vectorization
                             │
                             ▼
                  Linear SVM Classification
                             │
                             ▼
          Phishing / Legitimate Prediction
                             │
                             ▼
                 Flask Web Application
```

---

# Project Structure

```text
AI-Phishing-Detector/
│
├── data/
│   ├── Nazario.csv
│   └── Enron.csv
│
├── models/
│   ├── phishing_detector_model.pkl
│   └── tfidf_vectorizer.pkl
│
├── notebook/
│   └── phishing_detector.ipynb
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── templates/
│   └── index.html
│
├── app.py
├── requirements.txt
└── README.md
│
├── LICENSE
├── screenshots
└── .gitignore
```

---

# Dataset

This project uses two publicly available datasets.

## 1. Nazario Phishing Email Dataset

Purpose:

* Phishing Emails

Label:

* Phishing = 1

Columns:

* sender
* receiver
* date
* subject
* body
* urls
* label

Samples:

* 1,565 phishing emails

---

## 2. Enron Email Dataset

Purpose:

* Legitimate (Ham) Emails

Label:

* Legitimate = 0

Columns:

* subject
* body
* label

Samples:

* 29,767 legitimate emails

---

# Final Dataset

After combining both datasets:

| Class      |    Samples |
| ---------- | ---------: |
| Legitimate |     28,286 |
| Phishing   |      1,521 |
| **Total**  | **29,807** |

---

# Data Preprocessing

The following preprocessing steps were applied before training.

## 1. Merge Datasets

The phishing and legitimate datasets were merged into a single DataFrame.

---

## 2. Text Combination

The email subject and email body were combined into one text field.

```python
df["text"] = df["subject"] + " " + df["body"]
```

---

## 3. Text Cleaning

The following cleaning operations were performed:

* Convert text to lowercase
* Remove HTML tags
* Remove URLs
* Remove email addresses
* Remove numbers
* Remove punctuation
* Remove special characters
* Remove extra spaces

---

## 4. Stopword Removal

English stopwords were removed using NLTK.

Example:

```
the
is
are
was
were
to
of
for
and
```

---

## 5. Lemmatization

Words were converted to their base form.

Example:

```
running → run

cars → car

protecting → protect
```

---

# Feature Engineering

The cleaned text was transformed into numerical vectors using TF-IDF.

Configuration:

```python
TfidfVectorizer(
    max_features=10000,
    ngram_range=(1,2),
    min_df=2,
    max_df=0.95
)
```

Settings:

* Maximum Features: 10,000
* Unigrams
* Bigrams
* Ignore extremely rare words
* Ignore overly common words

---

# Train-Test Split

The dataset was divided into:

* Training Data: 80%
* Testing Data: 20%

Random State:

```python
42
```

---

# Machine Learning Models

Four machine learning algorithms were trained and evaluated.

## Logistic Regression

Accuracy: **98.93%**

Precision: **83.90%**

Recall: **97.70%**

F1 Score: **90.27%**

ROC-AUC: **98.34%**

---

## Multinomial Naive Bayes

Accuracy: **98.37%**

Precision: **82.24%**

Recall: **86.84%**

F1 Score: **84.48%**

ROC-AUC: **92.92%**

---

## Random Forest

Accuracy: **98.98%**

Precision: **96.55%**

Recall: **82.89%**

F1 Score: **89.20%**

ROC-AUC: **91.37%**

---

## Linear Support Vector Machine (Selected Model)

Accuracy: **99.61%**

Precision: **96.37%**

Recall: **96.05%**

F1 Score: **96.21%**

ROC-AUC: **97.93%**

---

# Why Linear SVM?

Among all evaluated models, the Linear SVM classifier achieved the highest overall performance while maintaining an excellent balance between Precision, Recall, and F1 Score.

It demonstrated:

* Highest Accuracy
* Excellent Precision
* Excellent Recall
* High Generalization Performance
* Fast Prediction Speed

Therefore, Linear SVM was selected as the final deployed model.

---

# Model Deployment

The trained model and TF-IDF vectorizer were saved using Joblib.

```python
joblib.dump(model, "models/phishing_detector_model.pkl")

joblib.dump(vectorizer, "models/tfidf_vectorizer.pkl")
```

The Flask application loads these files during startup and uses them for real-time email prediction.

---

# Technologies Used

## Programming

* Python

## Machine Learning

* Scikit-learn
* TF-IDF
* Linear SVM

## Data Processing

* Pandas
* NumPy
* NLTK

## Backend

* Flask

## Frontend

* HTML5
* CSS3
* Bootstrap 5
* JavaScript

## Model Serialization

* Joblib

---

# Installation

Clone the repository.

```bash
git clone https://github.com/AhmadNoor54/AI-Phishing-Detector.git
```

Navigate to the project directory.

```bash
cd AI-Phishing-Detector
```

Create a virtual environment.

```bash
python -m venv venv
```

Activate the environment.

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Run the application.

```bash
python app.py
```

Open your browser.

```
http://127.0.0.1:5000
```

---

# How It Works

1. User enters an email subject.
2. User pastes the email body.
3. The application cleans the text.
4. TF-IDF converts the text into feature vectors.
5. The trained Linear SVM model classifies the email.
6. The application displays:

   * Prediction
   * Confidence Score

---

# Future Improvements

* BERT-based phishing detection
* LSTM implementation
* Explainable AI (SHAP/LIME)
* Email (.eml) file upload
* URL reputation analysis
* OCR for image-based phishing
* Docker deployment
* REST API
* Cloud deployment (AWS/Azure)

---

# Author

**Ahmad Noor**
