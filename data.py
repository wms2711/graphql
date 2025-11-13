import json
import os
from typing import List, Dict

DB_FILE = "books.json"

def load_books() -> List[Dict]:
    if not os.path.exists(DB_FILE):
        return []
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_books(books: List[Dict]):
    with open(DB_FILE, "w") as f:
        json.dump(books, f, indent=2)