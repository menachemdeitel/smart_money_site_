from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "supersecretkey"

@app.route("/")
def home():
    lang = session.get("lang", "he")
    return render_template("home.html", lang=lang)

@app.route("/set_language/<lang>")
def set_language(lang):
    session["lang"] = lang
    return redirect(request.referrer or url_for("home"))

@app.route("/budget")
def budget():
    lang = session.get("lang", "he")
    return render_template("budget.html", lang=lang)

@app.route("/tips", methods=["GET", "POST"])
def tips():
    lang = session.get("lang", "he")
    result = None
    if request.method == "POST":
        q1 = request.form.get("q1")
        q2 = request.form.get("q2")
        if q1 == "safe" and q2 == "long":
            result = "משקיע זהיר" if lang == "he" else "Safe Investor"
        else:
            result = "משקיע הרפתקן" if lang == "he" else "Adventurous Investor"
    return render_template("tips.html", lang=lang, result=result)

@app.route("/invest")
def invest():
    lang = session.get("lang", "he")
    return render_template("invest.html", lang=lang)

@app.route("/game")
def game():
    lang = session.get("lang", "he")
    return render_template("game.html", lang=lang)

@app.route("/coffee", methods=["GET", "POST"])
def coffee():
    lang = session.get("lang", "he")
    result = None
    if request.method == "POST":
        price = float(request.form.get("price", 0))
        freq = int(request.form.get("freq", 0))
        yearly = price * freq * 365
        result = yearly
    return render_template("coffee.html", lang=lang, result=result)

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    lang = session.get("lang", "he")
    score = None
    if request.method == "POST":
        score = 0
        if request.form.get("q1") == "save":
            score += 1
        if request.form.get("q2") == "stocks":
            score += 1
    return render_template("quiz.html", lang=lang, score=score)

if __name__ == "__main__":
    app.run(debug=True)
