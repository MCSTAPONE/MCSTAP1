# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWMetadataLoaderService:

    @staticmethod
    def load_infoobject(
        infoobject_name,
        object_type,
        object_status,
        owner_name,
        bw_application,
        field_name
    ):

        conn = get_bw_connection()
        cur = conn.cursor()

        try:

            cur.execute("""
                INSERT INTO bw_infoobject
                (
                    infoobject_name,
                    object_type,
                    object_status,
                    owner_name,
                    bw_application,
                    field_name
                )
                VALUES
                (
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    %s
                )
                ON CONFLICT
                (
                    infoobject_name
                )
                DO NOTHING
            """,
            (
                infoobject_name,
                object_type,
                object_status,
                owner_name,
                bw_application,
                field_name
            ))

            conn.commit()

        finally:

            cur.close()
            conn.close()


    @staticmethod
    def load_query(
        query_name,
        owner_name,
        info_area,
        changed_by,
        changed_on
    ):

        conn = get_bw_connection()
        cur = conn.cursor()

        try:

            cur.execute("""
                INSERT INTO bw_query
                (
                    query_name,
                    owner_name,
                    info_area,
                    changed_by,
                    changed_on
                )
                VALUES
                (
                    %s,
                    %s,
                    %s,
                    %s,
                    %s
                )
                ON CONFLICT
                (
                    query_name
                )
                DO NOTHING
            """,
            (
                query_name,
                owner_name,
                info_area,
                changed_by,
                changed_on
            ))

            conn.commit()

        finally:

            cur.close()
            conn.close()


    @staticmethod
    def load_process_chain(
        chain_id,
        process_type,
        variant_name
    ):

        conn = get_bw_connection()
        cur = conn.cursor()

        try:

            cur.execute("""
                INSERT INTO
                bw_process_chain_repository
                (
                    chain_id,
                    process_type,
                    variant_name
                )
                VALUES
                (
                    %s,
                    %s,
                    %s
                )
                ON CONFLICT
                (
                    chain_id,
                    process_type,
                    variant_name
                )
                DO NOTHING
            """,
            (
                chain_id,
                process_type,
                variant_name
            ))

            conn.commit()

        finally:

            cur.close()
            conn.close()