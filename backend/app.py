from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from vector_store import search_document

app = Flask(__name__, template_folder="../templates")
CORS(app)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():
    data = request.json
    query = data["query"]

    result = search_document(query)

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)