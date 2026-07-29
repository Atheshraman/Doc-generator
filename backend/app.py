from flask import Flask, request
from flask_cors import CORS
import traceback
import os

from agent import DocumentationAgent

app = Flask(__name__)
CORS(app)

agent = DocumentationAgent()


@app.route("/")
def home():
    return {"message": "Backend is running"}


@app.route("/generate", methods=["POST"])
def generate():
    try:
        if "file" not in request.files:
            return {"error": "No file uploaded"}, 400

        file = request.files["file"]

        if file.filename == "":
            return {"error": "No file selected"}, 400

        if not file.filename.endswith(".py"):
            return {"error": "Only Python (.py) files are allowed"}, 400

        code = file.read().decode("utf-8")

        markdown = agent.run_from_text(code)

        return {"markdown": markdown}

    except Exception as e:
        traceback.print_exc()
        return {"error": str(e)}, 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)