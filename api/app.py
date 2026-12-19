
from flask import Flask, jsonify, request

app = Flask(__name__)

# Basic health-check endpoint
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "service": "HAVE Medicine RAG API"
    }), 200


# Medicine recommendation endpoint
@app.route("/api/v1/medicines/recommend", methods=["POST"])
def recommend_medicines():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Request body must be valid JSON."
        }), 400

    # Temporary response until we connect the existing RAG pipeline.
    return jsonify({
        "status": "received",
        "message": "Payload received successfully.",
        "received_data": data
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
