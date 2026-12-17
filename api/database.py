import os
from database.local_postgres import connect_local
import psycopg2


def get_connection():

    if os.environ.get("MCSTAP_DATABASE_URL"):
        return psycopg2.connect(os.environ["MCSTAP_DATABASE_URL"])

    conn = connect_local(
        host="localhost",
        database="sap_automation",
        user="postgres",
        password="Podravka"
    )

    return conn