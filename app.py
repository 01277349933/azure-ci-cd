from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>Azure CI/CD Pipeline — CodeAlpha DevOps Internship</h2>
    <p>This app is deployed via Azure Pipelines → Azure Container Registry → Azure App Service.</p>
    <p>Check <a href="/health">/health</a> for status.</p>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "app": "azure-cicd-demo",
        "environment": os.getenv("ENVIRONMENT", "production")
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
