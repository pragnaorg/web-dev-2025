#
# File 1: app.py
#
# This is the main Flask application file that defines the routes and
# handles the web requests.
#
# To run this file:
# 1. Install required packages: `uv add flask`
# 2. Start the server: `uv run app.py`
# 3. Open your browser and go to http://127.0.0.1:5000
#
# To install the dependencies, you can also use `uv pip install -r requirements.txt`

import os
from flask import Flask, render_template, request, redirect, url_for
from todo_api import load_todos, add_todo, toggle_todo, delete_todo

# Get the directory of the current script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Define the path to the JSON file
JSON_FILE = os.path.join(BASE_DIR, 'todos.json')

# Create the Flask application instance
app = Flask(__name__)

# --- Routes ---

@app.route('/')
def index():
    """Renders the main page showing all to-dos."""
    try:
        todos = load_todos(JSON_FILE)
        return render_template('index.html', todos=todos)
    except Exception as e:
        return f"An error occurred: {e}", 500

@app.route('/add', methods=['POST'])
def add():
    """Handles adding a new to-do."""
    task = request.form.get('task')
    if task:
        try:
            add_todo(JSON_FILE, task)
            return redirect(url_for('index'))
        except Exception as e:
            return f"An error occurred while adding a task: {e}", 500
    return redirect(url_for('index'))

@app.route('/toggle/<int:todo_id>', methods=['POST'])
def toggle(todo_id):
    """Handles updating a to-do's status (e.g., done/not done)."""
    try:
        toggle_todo(JSON_FILE, todo_id)
        return redirect(url_for('index'))
    except Exception as e:
        return f"An error occurred while updating the task: {e}", 500

@app.route('/delete/<int:todo_id>', methods=['POST'])
def delete(todo_id):
    """Handles deleting a to-do."""
    try:
        delete_todo(JSON_FILE, todo_id)
        return redirect(url_for('index'))
    except Exception as e:
        return f"An error occurred while deleting the task: {e}", 500
    

if __name__ == "__main__":
    app.run(debug=True)