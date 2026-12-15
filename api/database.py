import os
import psycopg2


def get_connection():

    if os.environ.get("MCSTAP_DATABASE_URL"):
        return psycopg2.connect(os.environ["MCSTAP_DATABASE_URL"])

    conn = psycopg2.connect(
        host="localhost",
        database="sap_automation",
        user="postgres",
        password="Podravka"
    )

    return conn