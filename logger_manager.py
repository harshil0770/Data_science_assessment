import datetime
import os

LOG_FILE = 'transactions.log'

def log_transaction(message):
    """Logs a transaction message with a timestamp to the log file."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}\n"
    try:
        with open(LOG_FILE, 'a') as file:
            file.write(log_entry)
    except Exception as e:
        print(f"Error writing to log file: {e}")
