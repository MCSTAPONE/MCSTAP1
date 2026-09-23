# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWImpactAnalysisService:

    @staticmethod
    def get_objects():

        conn = get_bw_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT
                id,
                bw_object_name
            FROM bw_dependency_object
            ORDER BY bw_object_name
        """)

        rows = cur.fetchall()

        cur.close()
        conn.close()

        return rows

    @staticmethod
    def analyze(object_id):

        conn = get_bw_connection()
        cur = conn.cursor()

        visited = set()

        dependency_chain = []

        affected_processes = []
        affected_owners = []
        affected_areas = []

        def walk(parent_id, level=1):

            if parent_id in visited:
                return

            visited.add(parent_id)

            cur.execute("""
                SELECT
                    r.id,

                    s.id AS source_id,
                    s.bw_object_name AS source_object,

                    r.relationship_type,

                    t.id AS target_id,
                    t.bw_object_name AS target_object

                FROM bw_dependency_relationship r

                JOIN bw_dependency_object s
                    ON s.id = r.source_bw_object_id

                JOIN bw_dependency_object t
                    ON t.id = r.target_bw_object_id

                WHERE s.id = %s
            """, (parent_id,))

            relationships = cur.fetchall()

            for row in relationships:

                row["level"] = level

                dependency_chain.append(row)

                #
                # Business Process Lookup
                #
                cur.execute("""
                    SELECT
                        p.process_name,
                        p.process_owner,
                        p.business_area,
                        p.criticality

                    FROM bw_object_process_mapping m

                    JOIN bw_business_process p
                        ON p.id = m.process_id

                    WHERE m.bw_object_id = %s
                """, (row["target_id"],))

                process_rows = cur.fetchall()

                for process in process_rows:

                    affected_processes.append(
                        process["process_name"]
                    )

                    affected_owners.append(
                        process["process_owner"]
                    )

                    affected_areas.append(
                        process["business_area"]
                    )

                walk(
                    row["target_id"],
                    level + 1
                )

        walk(object_id)

        #
        # Remove duplicates
        #
        affected_processes = sorted(
            list(
                set(
                    affected_processes
                )
            )
        )

        affected_owners = sorted(
            list(
                set(
                    affected_owners
                )
            )
        )

        affected_areas = sorted(
            list(
                set(
                    affected_areas
                )
            )
        )

        #
        # Impact Count
        #
        impact_count = len(dependency_chain)

        #
        # Dependency Depth
        #
        max_depth = 0

        for item in dependency_chain:

            if item["level"] > max_depth:

                max_depth = item["level"]

        #
        # Technical Risk
        #
        if impact_count >= 10:

            risk_level = "CRITICAL"

        elif impact_count >= 5:

            risk_level = "HIGH"

        elif impact_count >= 3:

            risk_level = "MEDIUM"

        else:

            risk_level = "LOW"

        #
        # Business Impact
        #
        business_impact = "LOW"

        if len(affected_processes) >= 3:

            business_impact = "CRITICAL"

        elif len(affected_processes) >= 2:

            business_impact = "HIGH"

        elif len(affected_processes) >= 1:

            business_impact = "MEDIUM"

        cur.close()
        conn.close()

        return {

            "dependencies": dependency_chain,

            "impact_count": impact_count,

            "dependency_depth": max_depth,

            "risk_level": risk_level,

            "affected_processes":
                affected_processes,

            "affected_owners":
                affected_owners,

            "affected_areas":
                affected_areas,

            "business_impact":
                business_impact
        }