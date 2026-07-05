from flask import Flask, render_template
app = Flask(__name__)


# ------------------------------------------------------------------ #
# Routes                                                              #
# ------------------------------------------------------------------ #


@app.route("/")
def landing():
    return render_template("landing.html")

@app.route("/analytics")
def analytics():
    return render_template("analytics.html")





if __name__ == "__main__":
        app.run(debug = True, port=5001)