#!/usr/bin/python3
"""Flask app that shows products read from json, csv or sqlite."""
import csv
import json
import os
import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

FOLDER = os.path.dirname(__file__)
DB_PATH = os.path.join(FOLDER, 'products.db')


def create_database():
    """Create the products.db file with the example products."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL
        )
    ''')
    cursor.execute('''
        INSERT OR IGNORE INTO Products (id, name, category, price)
        VALUES
        (1, 'Laptop', 'Electronics', 799.99),
        (2, 'Coffee Mug', 'Home Goods', 15.99)
    ''')
    conn.commit()
    conn.close()


# make the database if it is not there yet
if not os.path.exists(DB_PATH):
    create_database()


@app.route('/')
def home():
    """Show the home page."""
    return render_template('index.html')


@app.route('/about')
def about():
    """Show the about page."""
    return render_template('about.html')


@app.route('/contact')
def contact():
    """Show the contact page."""
    return render_template('contact.html')


@app.route('/items')
def items():
    """Read the items from items.json and show them in a list."""
    path = os.path.join(FOLDER, 'items.json')
    try:
        with open(path) as f:
            data = json.load(f)
        item_list = data.get('items', [])
    except (OSError, ValueError):
        # file missing or not valid json, show the empty message
        item_list = []
    return render_template('items.html', items=item_list)


def read_json(path):
    """Return the list of products from a json file."""
    with open(path) as f:
        return json.load(f)


def read_csv(path):
    """Return the list of products from a csv file."""
    product_list = []
    with open(path, newline='') as f:
        for row in csv.DictReader(f):
            # csv gives only text, so convert to the same types as json
            row['id'] = int(row['id'])
            row['price'] = float(row['price'])
            product_list.append(row)
    return product_list


def read_sql(path):
    """Return the list of products from the sqlite database."""
    if not os.path.exists(path):
        raise OSError("database file not found")
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, category, price FROM Products')
        rows = cursor.fetchall()
    finally:
        conn.close()
    return [dict(row) for row in rows]


@app.route('/products')
def products():
    """Show the products from json, csv or sql, all or only one id."""
    source = request.args.get('source')
    product_id = request.args.get('id')
    error = None
    product_list = []

    if source == 'json':
        reader = read_json
        path = os.path.join(FOLDER, 'products.json')
    elif source == 'csv':
        reader = read_csv
        path = os.path.join(FOLDER, 'products.csv')
    elif source == 'sql':
        reader = read_sql
        path = DB_PATH
    else:
        reader = None
        error = "Wrong source"

    if reader is not None:
        try:
            product_list = reader(path)
        except (OSError, ValueError, KeyError, sqlite3.Error):
            error = "Could not read the data file"

    # filter by id if there is one
    if error is None and product_id is not None:
        found = []
        for product in product_list:
            if str(product['id']) == product_id:
                found.append(product)
        product_list = found
        if len(product_list) == 0:
            error = "Product not found"

    return render_template('product_display.html', products=product_list,
                           error=error)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
