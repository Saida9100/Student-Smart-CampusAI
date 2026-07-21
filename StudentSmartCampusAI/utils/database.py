import json
import os

DB_DIR = "database"

# Ensure database directory exists
if not os.path.exists(DB_DIR):
    os.makedirs(DB_DIR)

def get_file_path(filename: str) -> str:
    """Returns the full path to a database file."""
    return os.path.join(DB_DIR, filename)

def init_db_file(filename: str, default_data=None):
    """Initializes a JSON file if it doesn't exist or is corrupted."""
    if default_data is None:
        default_data = []
    
    filepath = get_file_path(filename)
    if not os.path.exists(filepath):
        write_db(filename, default_data)
    else:
        try:
            read_db(filename)
        except (json.JSONDecodeError, ValueError):
            # File is corrupted or empty
            write_db(filename, default_data)

def read_db(filename: str):
    """Safely reads data from a JSON file."""
    filepath = get_file_path(filename)
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def write_db(filename: str, data) -> bool:
    """Safely writes data to a JSON file."""
    filepath = get_file_path(filename)
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        return True
    except Exception as e:
        print(f"Error writing to {filename}: {e}")
        return False

# Initialize necessary files
for file in ["users.json", "students.json", "attendance.json", "announcements.json", "notices.json", "history.json"]:
    init_db_file(file)
