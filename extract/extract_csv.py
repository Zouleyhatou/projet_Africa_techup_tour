import os
import yaml
import logging
from datetime import datetime

# Configuration du logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def load_config():
    """Charge le fichier de configuration YAML"""
    try:
        with open("config/config.yaml", "r") as file:
            return yaml.safe_load(file)
    except Exception as e:
        logging.error(f"Erreur lors du chargement du fichier config : {e}")
        raise

def extract_csv():
    """Simulation d'extraction CSV"""
    config = load_config()

    raw_path = config["paths"]["raw_data"]
    output_file = config["sources"]["csv"]["output_file"]

    os.makedirs(raw_path, exist_ok=True)

    output_path = os.path.join(raw_path, output_file)

    try:
        # Simulation (offline)
        with open(output_path, "w") as f:
            f.write("id,name,date\n")
            f.write(f"1,Sample Data,{datetime.now()}\n")

        logging.info(f"Extraction CSV réussie : {output_path}")

    except Exception as e:
        logging.error(f"Erreur pendant l'extraction CSV : {e}")
        raise

if __name__ == "__main__":
    extract_csv()
