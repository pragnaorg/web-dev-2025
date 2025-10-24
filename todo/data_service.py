import json
import os

# Path to the JSON file
FILE_PATH = "data.json"


def load_data():
    """Load data from the JSON file (returns a list)."""
    if not os.path.exists(FILE_PATH):
        return []
    with open(FILE_PATH, "r") as file:
        return json.load(file)

def save_data(data):
    """Save data back to the JSON file."""
    with open(FILE_PATH, "w") as file:
        json.dump(data, file, indent=4)

# -------------------------------
# CRUD FUNCTIONS
# -------------------------------

def create_entry(entry):
    """Add a new entry (dict) to the JSON file."""
    data = load_data()
    data.append(entry)
    save_data(data)

def read_entries():
    """Read all entries from the JSON file."""
    return load_data()

def update_entry(index, updated_entry):
    """Update an entry at a given index."""
    data = load_data()
    if 0 <= index < len(data):
        data[index] = updated_entry
        save_data(data)
        return True
    return False

def delete_entry(index):
    """Delete an entry at a given index."""
    data = load_data()
    if 0 <= index < len(data):
        removed = data.pop(index)
        save_data(data)
        return removed
    return None