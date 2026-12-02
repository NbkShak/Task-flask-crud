from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

lista = []

@app.route("/")
def hello_world():
    return "Bora tomar banho"

@app.route("/about")
def about():
    return "Página sobre"

@app.route("/tasks", methods=["GET"])
def tasks():
    return {
        "tasks": lista,
        "total_tasks": len(lista)
    }


app.run(debug=True)