import json
import os

STOCK_FILE = 'stock.json'

def load_stock():
    """Loads the fruit stock from the JSON file."""
    if not os.path.exists(STOCK_FILE):
        return {}
    try:
        with open(STOCK_FILE, 'r') as file:
            return json.load(file)
    except Exception as e:
        print(f"Error loading stock: {e}")
        return {}

def save_stock(stock_data):
    """Saves the fruit stock to the JSON file."""
    try:
        with open(STOCK_FILE, 'w') as file:
            json.dump(stock_data, file, indent=4)
    except Exception as e:
        print(f"Error saving stock: {e}")
