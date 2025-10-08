from flask import Flask, jsonify
import json

app = Flask(__name__)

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


if __name__ == '__main__':
    app.run(debug=True)
    
#     1. Create a new GitHub repository.
# Clone the repository to your local machine using SSH (generate an SSH key if needed, add the public key to your GitHub account).
# Create a new branch named after your username (e.g., Tutedude).
# Add your Flask project files to this branch.
# Commit the changes and merge the branch into the main branch.