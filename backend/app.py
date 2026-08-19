from flask import Flask, request, jsonify
from flask_cors import CORS
from sentiment import analyze_sentiment
from logic import generate_response
from eliza import eliza_response

app = Flask(__name__)
CORS(app)
@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
    return response
@app.route("/process", methods=["POST"])
def process_text():
    data = request.get_json()
    user_text = data.get("text", "").strip()

    if not user_text:
        return jsonify({
            "emotion": "none",
            "confidence": 0,
            "response": "i… i… i… ca—n't pr—ocess em—pty in—put"
        })

    result = analyze_sentiment(user_text)
    emotion = result["emotion"]
    confidence = result["confidence"]

    if confidence < 0.40:
        final_response = eliza_response(user_text)
    else:
        final_response = generate_response(emotion)

    return jsonify({
        "emotion": emotion,
        "confidence": confidence,
        "response": final_response
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
