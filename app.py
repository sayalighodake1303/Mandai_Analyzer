from flask import Flask, render_template, request
from gemini_ai import get_ai_prediction

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        return render_template("dashboard.html")
    return render_template("login.html")

@app.route("/predict", methods=["POST"])
def predict():
    crop = request.form["crop"]
    place = request.form["place"]
    date = request.form["date"]

    result = get_ai_prediction(crop, place, date)
    return render_template("result.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)                                                            


























