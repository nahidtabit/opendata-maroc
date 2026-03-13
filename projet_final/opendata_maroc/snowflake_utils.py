import csv
import os
import snowflake.connector
from django.conf import settings


def get_connection():
    cfg = settings.SNOWFLAKE_CONFIG
    return snowflake.connector.connect(
        user=cfg['user'],
        password=cfg['password'],
        account=cfg['account'],
        warehouse=cfg['warehouse'],
        database=cfg['database'],
        schema=cfg['schema'],
    )


def setup_database():
    """
    Cree la base, la table, et charge le CSV.
    A lancer une seule fois avec : python setup_snowflake.py
    """
    cfg = settings.SNOWFLAKE_CONFIG
    conn = snowflake.connector.connect(
        user=cfg['user'],
        password=cfg['password'],
        account=cfg['account'],
        warehouse=cfg['warehouse'],
    )
    cur = conn.cursor()

    cur.execute("CREATE DATABASE IF NOT EXISTS OPENDATA_MAROC")
    cur.execute("USE DATABASE OPENDATA_MAROC")
    cur.execute("USE SCHEMA PUBLIC")

    cur.execute("""
        CREATE TABLE IF NOT EXISTS REGIONS (
            region               VARCHAR,
            population_2024      NUMBER,
            taux_alphabetisation FLOAT,
            pib_milliards        FLOAT,
            taux_chomage         FLOAT,
            taux_scolarisation   FLOAT,
            pib_habitant         NUMBER
        )
    """)

    cur.execute("SELECT COUNT(*) FROM REGIONS")
    if cur.fetchone()[0] == 0:
        csv_path = os.path.join(
            os.path.dirname(__file__), '..', 'data', 'regions_maroc.csv'
        )
        with open(csv_path, encoding='utf-8') as f:
            for row in csv.DictReader(f):
                cur.execute(
                    "INSERT INTO REGIONS VALUES (%s,%s,%s,%s,%s,%s,%s)",
                    (
                        row['region'],
                        int(row['population_2024']),
                        float(row['taux_alphabetisation']),
                        float(row['pib_milliards']),
                        float(row['taux_chomage']),
                        float(row['taux_scolarisation']),
                        int(row['pib_habitant']),
                    )
                )
        print("Donnees chargees !")
    else:
        print("Donnees deja presentes.")

    conn.commit()
    cur.close()
    conn.close()


def get_regions(filtre=None):
    """Retourne toutes les regions ou une seule si filtre est donne."""
    conn = get_connection()
    cur = conn.cursor()

    if filtre:
        cur.execute("SELECT * FROM REGIONS WHERE region = %s", (filtre,))
    else:
        cur.execute("SELECT * FROM REGIONS ORDER BY population_2024 DESC")

    cols = [c[0].lower() for c in cur.description]
    data = [dict(zip(cols, row)) for row in cur.fetchall()]

    cur.close()
    conn.close()
    return data
