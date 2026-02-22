from flask import Flask, render_template, request
from phishing_logic import check_url
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    score = None
    result = None
    url = ""

    if request.method == "POST":
        url = request.form["url"]
        score, result = check_url(url)

    return render_template(
        "index.html",
        score=score,
        result=result,
        url=url
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)