from flask import Flask, jsonify
import mysql.connector
from pymongo import MongoClient
from flask import Flask, jsonify, render_template

app = Flask(__name__)

# Database connection config
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'vedo1234',
    'database': 'ecommerce'
}
# MongoDB config
mongo_client = MongoClient("mongodb://127.0.0.1:27017/")
mongo_db = mongo_client["ecommerce"]
reviews_collection = mongo_db["reviews"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/customers")
def get_customers():
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM customers")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(rows)

@app.route("/reviews")
def get_reviews():
    reviews = list(reviews_collection.find({}, {"_id": 0}))
    print("Fetched reviews:", reviews)
    return jsonify(reviews)

@app.route("/dynamic")
def dynamic_dashboard():
    reviews = list(reviews_collection.find({}, {"_id": 0}))
    product_names = [r["product"] for r in reviews]
    ratings = [r["rating"] for r in reviews]
    return render_template("dynamic.html", product_names=product_names, ratings=ratings)

if __name__ == "__main__":
    app.run(debug=True)
