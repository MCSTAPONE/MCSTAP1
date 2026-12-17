from database.local_postgres import connect_local


def get_connection():
    return connect_local(
        host="localhost",
        database="sap_automation",
        user="postgres",
        password="Podravka"
    )