from datetime import datetime
from utils.database import read_db, write_db

def log_activity(action: str, username: str):
    """Logs an activity into history.json."""
    history = read_db("history.json")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = {
        "timestamp": timestamp,
        "username": username,
        "action": action
    }
    history.append(entry)
    write_db("history.json", history)

def get_current_date():
    """Returns current date in YYYY-MM-DD format."""
    return datetime.now().strftime("%Y-%m-%d")

def generate_id(prefix: str, db_file: str, id_field: str) -> str:
    """Generates a unique ID for new records based on existing ones."""
    records = read_db(db_file)
    if not records:
        return f"{prefix}001"
    
    max_id = 0
    for record in records:
        record_id_str = record.get(id_field, "")
        if record_id_str.startswith(prefix):
            try:
                num = int(record_id_str.replace(prefix, ""))
                if num > max_id:
                    max_id = num
            except ValueError:
                pass
                
    return f"{prefix}{(max_id + 1):03d}"
