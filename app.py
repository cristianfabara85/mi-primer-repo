from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def hello():
    return "Hola Mundo", 200

@app.route("/health/live", methods=["GET"])
def liveness():
    return jsonify({
        "status": "UP"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
