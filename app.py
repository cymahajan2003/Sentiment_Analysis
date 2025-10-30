from flask import Flask, render_template, request
from backend.nlp_logic import analyze_sentiment

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    user_message = request.form["message"]
    result = analyze_sentiment(user_message)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
