import os
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    environment = os.getenv("APP_ENV", "development")

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Python Deployment Test</title>

        <style>
            body {{
                font-family: Arial, sans-serif;
                max-width: 700px;
                margin: 80px auto;
                padding: 20px;
                text-align: center;
                background: #ffffff;
                color: #111827;
            }}

            .success {{
                color: #16a34a;
            }}

            .box {{
                background: #f3f4f6;
                padding: 20px;
                border-radius: 12px;
                margin-top: 25px;
            }}

            code {{
                background: #e5e7eb;
                padding: 4px 8px;
                border-radius: 5px;
            }}
        </style>
    </head>

    <body>
        <h1 class="success">🚀 Deployment Successful!</h1>

        <p>
            Your Python application was successfully deployed
            using EasySolveAI Cloud Deployment.
        </p>

        <div class="box">
            <p>
                <strong>Runtime:</strong> Python
            </p>

            <p>
                <strong>Status:</strong> Running
            </p>

            <p>
                <strong>Environment:</strong> {environment}
            </p>
        </div>
    </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "message": "Python deployment is healthy"
    })


@app.route("/api/info")
def info():
    return jsonify({
        "application": "Python Deployment Test",
        "runtime": "Python",
        "status": "running",
        "environment": os.getenv("APP_ENV", "development")
    })


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port
    )