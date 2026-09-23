# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWMetadataConnector:

    @staticmethod
    def get_infoobjects():

        conn = get_bw_connection()

        cur = conn.cursor()

        try:

            cur.execute("""
                SELECT
                    IOBJNM,
                    IOBJTP,
                    OBJSTAT,
                    OWNER,
                    BWAPPL,
                    FIELDNM
                FROM RSDIOBJ
                WHERE OBJVERS = 'A'
                ORDER BY IOBJNM
            """)

            return cur.fetchall()

        finally:

            cur.close()
            conn.close()

    @staticmethod
    def get_queries():

        conn = get_bw_connection()

        cur = conn.cursor()

        try:

            cur.execute("""
                SELECT
                    COMPID,
                    OWNER,
                    INFOAREA,
                    TSTPNM,
                    TSTPDAT
                FROM RSZCOMPDIR
                WHERE OBJVERS = 'A'
                ORDER BY COMPID
            """)

            return cur.fetchall()

        finally:

            cur.close()
            conn.close()

    @staticmethod
    def get_process_chains():

        conn = get_bw_connection()

        cur = conn.cursor()

        try:

            cur.execute("""
                SELECT
                    CHAIN_ID,
                    TYPE,
                    VARIANTE
                FROM RSPCCHAIN
                WHERE OBJVERS = 'A'
                ORDER BY CHAIN_ID
            """)

            return cur.fetchall()

        finally:

            cur.close()
            conn.close()