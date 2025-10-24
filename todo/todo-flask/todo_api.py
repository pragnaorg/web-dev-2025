#
# This file abstracts all the file handling logic for the to-do list.
# It uses the json module to read and write to the todos.json file.
#
import json
import os

def load_todos(filepath):
    """
    Loads to-dos from a JSON file.

    Args:
        filepath (str): The path to the JSON file.

    Returns:
        list: A list of to-do dictionaries, or an empty list if the file
              doesn't exist or is empty.
    """
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
            # Ensure the loaded data is a list
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, FileNotFoundError):
        # Return an empty list if the file is not valid JSON or not found
        return []

def save_todos(filepath, todos):
    """
    Saves a list of to-dos to a JSON file.

    Args:
        filepath (str): The path to the JSON file.
        todos (list): A list of to-do dictionaries to save.
    """
    with open(filepath, 'w') as f:
        json.dump(todos, f, indent=4)

def add_todo(filepath, task):
    """
    Adds a new to-do to the list and saves it.

    Args:
        filepath (str): The path to the JSON file.
        task (str): The task description for the new to-do.
    """
    todos = load_todos(filepath)
    new_id = 1
    if todos:
        # Find the max ID to create a new unique ID
        new_id = max(t.get('id', 0) for t in todos) + 1
    
    new_todo = {
        'id': new_id,
        'task': task,
        'completed': False
    }
    todos.append(new_todo)
    save_todos(filepath, todos)

def update_todo(filepath, todo_id, new_task):
    """
    Updates the task description of an existing to-do.

    Args:
        filepath (str): The path to the JSON file.
        todo_id (int): The ID of the to-do to update.
        new_task (str): The new task description.
    """
    todos = load_todos(filepath)
    for todo in todos:
        if todo.get('id') == todo_id:
            todo['task'] = new_task
            break
    save_todos(filepath, todos)

def toggle_todo(filepath, todo_id):
    """
    Toogle done/not done
    Args:
        todo_id (int): The ID of the to-do to update.
    """
    todos = load_todos(filepath)
    for todo in todos:
        if todo.get('id') == todo_id:
            todo['completed'] = not todo['completed']
            break
    save_todos(filepath, todos)


def delete_todo(filepath, todo_id):
    """
    Deletes a to-do from the list.

    Args:
        filepath (str): The path to the JSON file.
        todo_id (int): The ID of the to-do to delete.
    """
    todos = load_todos(filepath)
    todos = [todo for todo in todos if todo.get('id') != todo_id]
    save_todos(filepath, todos)