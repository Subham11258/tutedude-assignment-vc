from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient
import json

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('todo.html')

@app.route('/api', methods=['GET'])
def get_data():
    try:
        with open("data.json", "r") as f:
            data = json.load(f)
        return jsonify(data) 
    except FileNotFoundError:
        return jsonify({"error": "Data file not found"}), 404
    except json.JSONDecodeError:
        return jsonify({"error": "Invalid JSON format in data file"}), 500

client = MongoClient("mongodb+srv://subham:kokabura@subhamcluster.u8mishu.mongodb.net/?retryWrites=true&w=majority&appName=SubhamCluster")
db = client["mydatabase"]
collection = db["todoitems"]

@app.route('/submittodoitem', methods=['POST'])
def submit_todo():
    data = request.get_json()
    item_name = data.get('itemName')
    item_description = data.get('itemDescription')

    if not item_name or not item_description:
        return jsonify({"error": "Both fields are required"}), 400

    collection.insert_one({
        "itemName": item_name,
        "itemDescription": item_description
    })

    return jsonify({"message": "To-Do item added successfully!"}), 201


if __name__ == '__main__':
    app.run(debug=True)
    
#     1. Create a new GitHub repository.
# Clone the repository to your local machine using SSH (generate an SSH key if needed, add the public key to your GitHub account).
# Create a new branch named after your username (e.g., Tutedude).
# Add your Flask project files to this branch.
# Commit the changes and merge the branch into the main branch.