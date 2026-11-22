class BWRSRTQueryClassifierService:

    def run(self):

        print("=" * 80)
        print("BW RSRT QUERY CLASSIFICATION")
        print("=" * 80)

        records = self.repository.get_all_nodes()

        for record in records:

            metadata = self.tree_extractor.extract_node_metadata(
                self.tree,
                record["node_key"]
            )

            record.update(metadata)

            self.sync.classify_record(record)

        print("Classification finished")