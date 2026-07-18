from flask import Flask, render_template, request
import joblib
import re

app = Flask(__name__)

# Load model and vectorizer
model = joblib.load("models/phishing_detector_model.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'<.*?>', ' ', text)
    text = re.sub(r'http\S+|www\S+|https\S+', ' ', text)
    text = re.sub(r'\S+@\S+', ' ', text)
    text = re.sub(r'\d+', ' ', text)
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def predict_email(subject, body):

    email = subject + " " + body

    email = clean_text(email)

    email_vector = vectorizer.transform([email])

    prediction = model.predict(email_vector)[0]

    # Decision score
    score = model.decision_function(email_vector)[0]

    # Convert score into confidence percentage
    confidence = min(abs(score) * 20 + 50, 99.99)

    if prediction == 1:
        label = "Phishing Email"
    else:
        label = "Legitimate Email"

    return label, round(confidence, 2)


@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    confidence = None
    
    if request.method == "POST":
        subject = request.form["subject"]
        body = request.form["body"]

        prediction, confidence = predict_email(subject, body)

    return render_template("index.html", prediction=prediction, confidence=confidence)


if __name__ == "__main__":
    app.run(debug=True)