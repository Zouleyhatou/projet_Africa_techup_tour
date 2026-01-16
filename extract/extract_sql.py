import os
import yaml
import logging
import sqlite3
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def load_config():
    with open("config/config.yaml", "r") as file:
        return yaml.safe_load(file)

def extract_sql():
    config = load_config()
    db_path = config["sources"]["sql"]["database"]
    raw_path = config["paths"]["raw_data"]

    os.makedirs(raw_path, exist_ok=True)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Création table si inexistante
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY,
            name TEXT,
            created_at TEXT
        )
    """)

    # Insertion d'une donnée test
    cursor.execute(
        "INSERT INTO events (name, created_at) VALUES (?, ?)",
        ("TechUp Event", datetime.now().isoformat())
    )

    conn.commit()

    # Extraction
    cursor.execute("SELECT * FROM events")
    rows = cursor.fetchall()

    output_path = os.path.join(raw_path, "sql_data_raw.csv")

    with open(output_path, "w") as f:
        f.write("id,name,created_at\n")
        for row in rows:
            f.write(",".join(map(str, row)) + "\n")

    conn.close()
    logging.info("Extraction SQL réussie")

if __name__ == "__main__":
    extract_sql()
