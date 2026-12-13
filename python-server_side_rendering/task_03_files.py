#!/usr/bin/python3
"""Flask app that shows products read from json and csv files."""
import csv
import json
import os
from flask import Flask, render_template, request

app = Flask(__name__)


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
    path = os.path.join(os.path.dirname(__file__), 'items.json')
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


@app.route('/products')
def products():
    """Show the products from the json or csv file, all or only one id."""
    source = request.args.get('source')
    product_id = request.args.get('id')
    folder = os.path.dirname(__file__)
    error = None
    product_list = []

    if source == 'json':
        reader = read_json
        path = os.path.join(folder, 'products.json')
    elif source == 'csv':
        reader = read_csv
        path = os.path.join(folder, 'products.csv')
    else:
        reader = None
        error = "Wrong source"

    if reader is not None:
        try:
            product_list = reader(path)
        except (OSError, ValueError, KeyError):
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
