
from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv
from bson import ObjectId
import os
import json

# Load environment variables
load_dotenv()

# Create Flask application
app = Flask(__name__)

# Connect to MongoDB
client = MongoClient(os.getenv("MONGO_URI"))
db = client["flask_db"]
collection = db["submissions"]

# API route to read JSON data
@app.route('/api')
def api():
    with open('data.json', 'r') as file:
        return json.load(file)


# Home page
@app.route('/')
def home():
    return render_template('index.html')


# Existing form submission route
@app.route('/submit', methods=['POST'])
def submit():
    try:
        data = {
            "name": request.form['name'],
            "email": request.form['email'],
            "message": request.form['message']
        }

        collection.insert_one(data)

        return redirect(url_for('success'))

    except Exception as e:
        return render_template('index.html', error=str(e))


# NEW TODO API ROUTE
@app.route('/submittodoitem', methods=['POST'])
def submit_todo_item():
    try:
        data = request.get_json(silent=True) or request.form

        item_name = data.get('itemName')
        item_description = data.get('itemDescription')

        if not item_name or not item_description:
            return {
                "error": "Item Name and Item Description are required"
            }, 400

        todo_item = {
            "itemName": item_name,
            "itemDescription": item_description
        }

        result = collection.insert_one(todo_item)

        return {
            "message": "To-Do item submitted successfully",
            "inserted_id": str(result.inserted_id)
        }, 201

    except Exception as e:
        return {"error": str(e)}, 500


# Success page
@app.route('/success')
def success():
    return render_template('success.html')


# Run Flask application
if __name__ == '__main__':
    app.run(debug=True)
