# Projet Africa TechUp Tour – Pipeline ETL Industrialisé

## Objectif du projet
Ce projet a pour objectif de concevoir et mettre en œuvre un pipeline ETL
(Extract, Transform, Load) industrialisé en utilisant des outils standards
du Data Engineering.

Le pipeline permet :
- l’extraction de données depuis plusieurs sources (CSV, Web, SQL),
- la transformation des données avec Apache Spark,
- le chargement des données dans un stockage objet (MinIO),
- l’orchestration et le monitoring avec Apache Airflow.

## Architecture générale

Sources de données :
- Fichier CSV (Google Drive)
- Site Web (books.toscrape.com)
- Base de données SQL

Pipeline :
Sources → Bronze (données brutes) → Spark → Silver (données transformées)

## Technologies utilisées
- Python
- Apache Spark (PySpark)
- Apache Airflow
- MinIO (S3 compatible)
- Docker & Docker Compose
- Git

## Structure du projet
Voir l’arborescence des dossiers pour plus de détails.

## Lancement du projet
Le projet est conçu pour être lancé via Docker Compose.
Une fois Docker installé et configuré :

