# -*- coding: utf-8 -*-

import psycopg2
from psycopg2.extras import RealDictCursor


def get_bw_connection():

    return psycopg2.connect(
        host="localhost",
        database="bw_release_governance",
        user="postgres",
        password="Podravka",
        cursor_factory=RealDictCursor
    )