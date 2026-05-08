from flask import Flask, jsonify
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)

client = MongoClient("mongodb://localhost:27017/")
db = client["studentdb"]
collection = db["tasks"]

@app.route("/")
def home():
    return "Backend is running"

@app.route("/api/tasks")
def get_tasks():

    tasks = [
        {"title": "Learn React"},
        {"title": "Learn Flask"},
        {"title": "Connect MongoDB"}
    ]

    collection.delete_many({})

    collection.insert_many(tasks)

    data = list(collection.find({}, {"_id": 0}))

    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)