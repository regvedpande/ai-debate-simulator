"""Flask entry point for the AI debate simulator."""
from flask import Flask, render_template, request
from debate_simulator import DebateError, run_debate

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


@app.route("/", methods=["GET", "POST"])
def index():
    topic, debate, error = "", [], None
    if request.method == "POST":
        topic = request.form.get("topic", "").strip()
        try:
            debate = run_debate(topic)
        except DebateError as exc:
            error = str(exc)
    return render_template("index.html", topic=topic, debate=debate, error=error)


if __name__ == "__main__":
    app.run()
