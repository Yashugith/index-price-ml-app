import pickle
import numpy as np
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "super_secret_key_123"

# --------------------------
# Load your trained model
# --------------------------
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# --------------------------
# Preprocess input for prediction
# --------------------------
def preprocess_features(interest_rate, unemployment_rate):
    X = np.array([[interest_rate, unemployment_rate]], dtype=float)
    return X

# --------------------------
# Routes
# --------------------------
@app.route("/")
def home():
    return render_template("welcome.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "1234":
            session["user"] = username
            flash("Logged in successfully!", "success")
            return redirect(url_for("predict"))
        else:
            flash("Invalid login", "danger")

    return render_template("login.html")

@app.route("/predict", methods=["GET", "POST"])
def predict():
    if "user" not in session:
        return redirect(url_for("login"))

    prediction = None

    if request.method == "POST":
        try:
            interest_rate = float(request.form["interest_rate"])
            unemployment_rate = float(request.form["unemployment_rate"])

            X = preprocess_features(interest_rate, unemployment_rate)
            prediction = round(model.predict(X)[0], 2)

        except Exception as e:
            flash(f"Error: {e}", "danger")

    return render_template("predict.html", prediction=prediction)

@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out.", "info")
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
