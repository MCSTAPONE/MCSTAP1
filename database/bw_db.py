# -*- coding: utf-8 -*-

from database.local_postgres import connect_local
from psycopg2.extras import RealDictCursor


def get_bw_connection():

    return connect_local(
        host="localhost",
        database="bw_release_governance",
        user="postgres",
        password="Podravka",
        cursor_factory=RealDictCursor
    )