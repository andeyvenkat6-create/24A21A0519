from flask import Flask, jsonify
import os

app = Flask(__name__)

# Grocery products 
products = [
    {"id": 1, "name": "Rice", "price": 60},
    {"id": 2, "name": "Milk", "price": 30},
    {"id": 3, "name": "Sugar", "price": 45}
    {"id": 4, "name": "Tomatos", "price": 40},
    {"id": 5, "name": "Potatos", "price": 35}
]

cart = []
orders = []

#Home page
@app.route("/")
def home():
     return """
     <h1>ONLINE GROCERY DELIVERY</h1>
     <h2>Welcome toGrocery Store</h2>
     <p>Python Flask Cloud Application</p>
     <a href="/products">View Products</a><br><br>
     <a href="/cart">View products</a><br><br>
     <a href="/orders">Place order</a>
     """

#View products
@app.route("/products")
def view_products():
    return jsonify(products)

#Add rice to cart
@app.route("/cart")
def add_cart():
