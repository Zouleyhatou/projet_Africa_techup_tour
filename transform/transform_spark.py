import os
import yaml
import logging
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def load_config():
    with open("config/config.yaml", "r") as file:
        return yaml.safe_load(file)

def transform_data():
    config = load_config()

    raw_path = config["paths"]["raw_data"]
    processed_path = config["paths"]["processed_data"]

    os.makedirs(processed_path, exist_ok=True)

    spark = SparkSession.builder.appName(
        config["spark"]["app_name"]
    ).getOrCreate()

    # Lecture des trois sources
    csv_df = spark.read.csv(
        os.path.join(raw_path, "csv_data_raw.csv"),
        header=True,
        inferSchema=True
    )

    web_df = spark.read.csv(
        os.path.join(raw_path, "web_data_raw.txt"),
        header=True,
        inferSchema=True
    )

    sql_df = spark.read.csv(
        os.path.join(raw_path, "sql_data_raw.csv"),
        header=True,
        inferSchema=True
    )

    # Exemple de transformation :
    # - suppression des valeurs nulles
    # - renommage de colonnes

    cleaned_sql = sql_df.dropna() \
        .withColumnRenamed("name", "event_name")

    # Sauvegarde en Silver
    output_file = os.path.join(processed_path, "sql_data_clean.parquet")
    cleaned_sql.write.mode("overwrite").parquet(output_file)

    logging.info("Transformation Spark terminée avec succès")

    spark.stop()

if __name__ == "__main__":
    transform_data()
