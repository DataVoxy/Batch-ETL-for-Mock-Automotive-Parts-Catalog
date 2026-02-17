# Batch ETL for Mock Automotive Parts Catalog

Databricks PySpark + Delta Lake portfolio project.

**Goal**: Clean, standardize and quality-check a mock automotive parts catalog (part numbers, vehicle compatibility, pricing).

**Tech**: PySpark, Delta Lake (partitioning by make_year, ZORDER on part_number, OPTIMIZE), quality checks.

**Demo env**: Databricks Free Edition (serverless compute)

**Production notes**: Would run as scheduled Job on auto-scaling cluster with Photon enabled via Databricks Asset Bundles (IaC).

1. Generate mock data: python scripts/generate_mock_data.py
2. Upload notebook to Databricks → run on serverless
