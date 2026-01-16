import os
import yaml
import logging
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def load_config():
    with open("config/config.yaml", "r") as file:
        return yaml.safe_load(file)

def extract_web():
    config = load_config()
    raw_path = config["paths"]["raw_data"]

    os.makedirs(raw_path, exist_ok=True)

    output_path = os.path.join(raw_path, "web_data_raw.txt")

    try:
        # Simulation scraping offline
        with open(output_path, "w") as f:
            f.write("title,price,date\n")
            f.write(f"Sample Book,20€, {datetime.now()}\n")

        logging.info("Extraction Web réussie")

    except Exception as e:
        logging.error(f"Erreur extraction Web : {e}")
        raise

if __name__ == "__main__":
    extract_web()
