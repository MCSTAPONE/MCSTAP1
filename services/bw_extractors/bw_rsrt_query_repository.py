from typing import List, Dict


class BWRSRTQueryRepository:

    def __init__(self, db):
        self.db = db

    def get_all_nodes(self) -> List[Dict]:

        sql = """
        SELECT
            id,
            node_key,
            object_name,
            source_system,
            node_type,
            query_candidate,
            child_count,
            tree_type,
            icon_name,
            classification
        FROM bw_rsrt_query
        ORDER BY id
        """

        return self.db.fetch_ update_classification(
        self,
        node_key,
        child_count,
        tree_type,
        icon_name,
        classification,
        query_candidate,
        last_classified_at
    ):

        sql = """
        UPDATE bw_rsrt_query
           SET child_count = %s,
               tree_type = %s,
               icon_name = %s,
               classification = %s,
               query_candidate = %s,
               last_classified_at = %s
         WHERE node_key = %s
        """

        self.db.execute(
            sql,
            (
                child_count,
                tree_type,
                icon_name,
                classification,
                query_candidate,
                last_classified_at,
                node_key
            )
        )

    def get_query_candidates(self):

        sql = """
        SELECT *
        FROM bw_rsrt_query
        WHERE query_candidate = TRUE
        ORDER BY object_name
        """

        return self.db.fetch_all(sql)

    def get_folder_nodes(self):

        sql = """
        SELECT *
        FROM bw_rsrt_query
        WHERE classification = 'FOLDER'
        ORDER BY object_name
        """

        return self.db.fetch_all(sql)