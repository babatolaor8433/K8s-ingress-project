import os
from datetime import datetime
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/api/status")
def status():
    return jsonify({
        "service": "Backend API",
        "status": "Online",
        "pod_name": os.getenv("HOSTNAME", "unknown"),
        "timestamp": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
