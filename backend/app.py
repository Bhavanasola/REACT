import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)

MONGO_URI = os.environ.get("MONGO_URI")  # Read from Render environment variable
client = MongoClient(MONGO_URI)
db = client["mydatabase"]
collection = db["users"]

@app.route('/users', methods=['GET'])
def get_users():
    users = list(collection.find({}, {"_id": 0}))
    return jsonify(users)

@app.route('/users', methods=['POST'])
def add_user():
    data = request.json
    collection.insert_one(data)
    return jsonify({"message": "User added successfully!"})

if __name__ == '__main__':
    app.run(debug=True)
