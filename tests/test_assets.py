import pathlib, unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]

class GovernanceAssetTests(unittest.TestCase):
    def test_bundle_has_no_secrets_and_uses_serverless_compute(self):
        text = (ROOT / "databricks.yml").read_text() + (ROOT / "resources/jobs.yml").read_text()
        self.assertNotIn("job_clusters:", text)
        self.assertNotIn("new_cluster:", text)
        self.assertNotRegex(text.lower(), r"(token|password|client_secret):\s*[^$\s]")

    def test_catalog_schema_table_and_incremental_merge_exist(self):
        text = (ROOT / "src/governed_ingestion.py").read_text()
        for expected in ("CREATE CATALOG", "CREATE SCHEMA", "USING DELTA", ".merge(", "delta.enableChangeDataFeed"):
            self.assertIn(expected, text)

    def test_least_privilege_grants_include_negative_permission(self):
        text = (ROOT / "sql/setup_governance.sql").read_text()
        self.assertIn("GRANT SELECT", text)
        self.assertIn("REVOKE MODIFY", text)
        self.assertIn("portfolio_data_analysts", text)

if __name__ == "__main__": unittest.main()
