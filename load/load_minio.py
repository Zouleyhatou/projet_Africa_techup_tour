import os
import yaml
import logging
from datetime import datetime

try:
    from minio import Minio
except ImportError:
    Minio = None   # Permet de travailler offline

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def load_config():
    with open("config/config.yaml", "r") as file:
        return yaml.safe_load(file)

def load_to_minio():
    config = load_config()

    processed_path = config["paths"]["processed_data"]
    minio_conf = config["minio"]

    file_to_upload = os.path.join(
        processed_path,
        "sql_data_clean.parquet"
    )

    if not os.path.exists(file_to_upload):
        logging.error("Fichier transformé introuvable")
        return

    # Mode OFFLINE : pas d’erreur si minio n'est pas installé
    if Minio is None:
        logging.warning("MinIO non installé – simulation du chargement")
        logging.info(f"Fichier prêt pour envoi : {file_to_upload}")
        return

    client = Minio(
        endpoint=minio_conf["endpoint"].replace("http://", ""),
        access_key=minio_conf["access_key"],
        secret_key=minio_conf["secret_key"],
        secure=False
    )

    bucket = minio_conf["bucket"]

    if not client.bucket_exists(bucket):
        client.make_bucket(bucket)

    # Partitionnement par date
    partition = datetime.now().strftime("%Y/%m/%d")

    remote_path = f"{bucket}/silver/{partition}/sql_data_clean.parquet"

    client.fput_object(
        bucket_name=bucket,
        object_name=remote_path,
        file_path=file_to_upload
    )

    logging.info("Chargement MinIO effectué avec succès")

if __name__ == "__main__":
    load_to_minio()
