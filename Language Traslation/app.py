from flask import Flask, request, jsonify, render_template
from googletrans import Translator
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
translator = Translator()

@app.route("/")
def home():
    return render_template("index.html")   # Serves your HTML page

@app.route("/translate", methods=["POST"])
def translate_text():
    try:
        data = request.json
        text = data.get("text")
        source = data.get("source")
        target = data.get("target")

        result = translator.translate(text, src=source, dest=target)
        return jsonify({"translated_text": result.text})

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)