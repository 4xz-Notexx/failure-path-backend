from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json

    reflection = data.get("reflection", "").lower()
    skipped_topics = data.get("skipped_topics", [])
    days_gap = data.get("days_gap", 0)

    path = []

    if "confused" in reflection or "not sure" in reflection:
        path.append("Confusion")

    if len(skipped_topics) > 0:
        path.append("Avoidance")

    if days_gap > 3:
        path.append("Silence")

    if len(path) >= 3:
        path.append("Disengagement")

    return jsonify({
        "failure_path": " → ".join(path)
    })

if __name__ == "__main__":
    app.run(debug=True)
