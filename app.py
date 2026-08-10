from flask import Flask, render_template, jsonify
import os
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return render_template(
        "index.html",
        app_name="DeployTest",
        environment=os.getenv("ENVIRONMENT", "development"),
        time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "DeployTest",
        "environment": os.getenv("ENVIRONMENT", "development")
    })

@app.route("/api/status")
def status():
    return jsonify({
        "application": "DeployTest",
        "version": "1.0.0",
        "python": "Flask",
        "deployment": "ready"
    })

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
