#!/usr/bin/python3
"""Flask app that renders pages with Jinja, including a dynamic list."""
import json
import os
from flask import Flask, render_template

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


if __name__ == '__main__':
    app.run(debug=True, port=5000)
