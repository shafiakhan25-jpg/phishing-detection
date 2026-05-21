from flask import Flask, request, render_template_string
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

app = Flask(__name__)

# Load dataset
df = pd.read_csv("dataset.csv")

X = df.drop("label", axis=1)
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)

model = RandomForestClassifier(n_estimators=300, random_state=42)
model.fit(X_train, y_train)

# Feature extraction (IMPORTANT)
def extract_features(url):
    url = url.lower()
    return [[
        len(url),
        int("https" in url),
        int("@" in url),
        int("login" in url),
        int("free" in url),
        int("verify" in url)
    ]]

# PROFESSIONAL UI
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Phishing Detection System</title>
    <style>
        body {
            font-family: Arial;
            background: linear-gradient(120deg, #0f172a, #1e293b);
            color: white;
            text-align: center;
            padding-top: 80px;
        }
        input {
            padding: 12px;
            width: 350px;
            border-radius: 8px;
            border: none;
        }
        button {
            padding: 12px 25px;
            margin-top: 10px;
            border-radius: 8px;
            border: none;
            background: #22c55e;
            color: white;
            cursor: pointer;
            font-size: 16px;
        }
        .result {
            margin-top: 30px;
            font-size: 24px;
            font-weight: bold;
        }
    </style>
</head>
<body>

<h1>🔐 AI Phishing Detection System</h1>
<p>Enter a URL to check if it is Safe or Phishing</p>

<form method="post">
    <input name="url" placeholder="https://example.com">
    <br><br>
    <button type="submit">Check URL</button>
</form>

<div class="result">{{ result }}</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        url = request.form["url"]
        features = extract_features(url)
        prediction = model.predict(features)

        if prediction[0] == 1:
            result = "⚠ PHISHING WEBSITE DETECTED"
        else:
            result = "✅ SAFE WEBSITE"

    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    
    app.run(host="0.0.0.0", port=5000)