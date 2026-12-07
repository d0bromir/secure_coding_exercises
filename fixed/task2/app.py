from pathlib import Path

from flask import Flask, render_template, request

TEMPLATES = Path(__file__).parent / "templates"
app = Flask(__name__, template_folder=str(TEMPLATES))


@app.route("/search")
def search():
    query = request.args.get("q", "")
    return render_template("search.html", q=query)
