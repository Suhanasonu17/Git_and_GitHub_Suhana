from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv
import os
import json

load_dotenv()

app = Flask(__name__)

client = MongoClient(os.getenv("MONGO_URI"))
db = client["flask_db"]
collection = db["submissions"]

@app.route('/api')
def api():
    with open('data.json', 'r') as file:
        return json.load(file)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/submit', methods=['POST'])
def submit():
    try:
        data = {
            "name": request.form['name'],
            "email": request.form['email'],
            "message": request.form['message']
        }

        # Temporary error testing
        raise Exception("Test error: MongoDB connection failed")

        collection.insert_one(data)
        return redirect(url_for('success'))

    except Exception as e:
        return render_template('index.html', error=str(e))

@app.route('/success')
def success():
    return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True)