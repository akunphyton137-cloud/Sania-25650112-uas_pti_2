from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("pages/ai.html")

@app.route("/ai")
def ai():
    return render_template("pages/ai.html")

@app.route("/database")
def database():
    return render_template("pages/database.html")

@app.route("/hardware")
def hardware():
    return render_template("pages/hardware.html")

@app.route("/internet")
def internet():
    return render_template("pages/internet.html")

@app.route("/jaringan")
def jaringan():
    return render_template("pages/jaringan.html")

@app.route("/software")
def software():
    return render_template("pages/software.html")

if __name__ == "__main__":
    app.run(debug=True)
@app.route("/brainware")
def brainware():
    return render_template("pages/brainware.html")
    
