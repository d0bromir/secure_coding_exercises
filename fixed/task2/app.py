from flask import Flask, request, render_template
from pathlib import Path

TEMPLATES = Path(__file__).parent / "templates"

app = Flask(
    __name__,
    template_folder=str(TEMPLATES)
)


@app.route("/search")
def search():
    q = request.args.get("q", "")

    return render_template("search.html", q=q)


if __name__ == "__main__":
    app.run(debug=False)
