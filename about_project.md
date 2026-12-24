# Project: Healthcare Claims Lakehouse

**Repository:** `hc-claims-db-lh`

## 1. Project Overview

Build an enterprise-grade healthcare insurance claims data engineering reference implementation using Azure Databricks, PySpark, Delta Lake, Unity Catalog and Medallion Architecture.

The solution should support three healthcare insurance claim types:

- UB-04 – Institutional and hospital claims.
- HCFA/CMS-1500 – Professional and physician claims.
- Dental – Dental insurance claims.

The project should demonstrate realistic enterprise data engineering scenarios using synthetic healthcare claims data.

## 2. Technology Stack

- Azure Databricks
- Azure Data Lake Storage Gen2
- Python and PySpark
- Spark SQL
- Delta Lake
- Unity Catalog
- Lakeflow Jobs
- Lakeflow Spark Declarative Pipelines
- Azure Event Hubs
- Azure AI Search
- Power BI
- GitHub
- Databricks Declarative Automation Bundles
- Microsoft Entra ID and Managed Identity

## 3. Solution Architecture

Implement Medallion Architecture with three layers.

### Bronze Layer

- Ingest raw claims from CSV, JSON and Parquet files.
- Preserve original source data.
- Support batch and streaming ingestion.
- Implement incremental ingestion.
- Capture ingestion timestamps, source filenames and batch identifiers.
- Handle malformed records and ingestion failures.

### Silver Layer

- Clean and standardize claims.
- Implement schema validation.
- Remove duplicate claims.
- Handle null values and invalid records.
- Validate claim types and business rules.
- Implement Change Data Capture (CDC).
- Implement Slowly Changing Dimensions (SCD Type 1 and Type 2).
- Maintain claims status history.
- Maintain rejected records for investigation.

### Gold Layer

- Claims summary and aggregation.
- Approved, rejected and pending claims analysis.
- Claims payment analysis.
- Provider-level claims analysis.
- Monthly and yearly claims trends.
- Claim processing turnaround time.
- Business-ready datasets for Power BI and Azure AI Search.

## 4. Repository Structure

Create the following repository structure:

```text
hc-claims-db-lh/
├── 01_configuration/
│   ├── environment_config.py
│   └── claims_config.py
├── 02_common/
│   ├── common_functions.py
│   ├── logging.py
│   └── exception_handler.py
├── 03_bronze/
│   ├── ub04_ingestion.py
│   ├── hcfa_ingestion.py
│   └── dental_ingestion.py
├── 04_silver/
│   ├── ub04_transformation.py
│   ├── hcfa_transformation.py
│   └── dental_transformation.py
├── 05_gold/
│   ├── claims_summary.py
│   ├── claims_payment_analysis.py
│   └── claims_status_analysis.py
├── 06_data_quality/
│   ├── claims_validation.py
│   └── duplicate_detection.py
├── 07_integration/
│   ├── ai_search_indexing.py
│   └── external_system_sync.py
├── 08_orchestration/
│   └── master_claims_pipeline.py
├── 09_testing/
│   ├── unit_testing.py
│   └── integration_testing.py
├── sample_data/
│   ├── ub04/
│   ├── hcfa/
│   └── dental/
├── docs/
├── resources/
├── databricks.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## 5. Unity Catalog Structure

Use the following logical structure:

```text
healthcare_claims
├── bronze
│   ├── ub04_claims
│   ├── hcfa_claims
│   └── dental_claims
├── silver
│   ├── ub04_claims
│   ├── hcfa_claims
│   ├── dental_claims
│   ├── claims_status_history
│   └── rejected_claims
└── gold
    ├── claims_summary
    ├── claims_payment
    └── claims_status
```

Keep catalog names, schema names, storage paths and environment-specific settings configurable.

## 6. Sample Claims Data

Generate synthetic healthcare claims containing fields such as:

- ClaimId
- ClaimTypeId
- ClaimType
- MemberId
- ProviderId
- DiagnosisCode
- ProcedureCode
- ClaimAmount
- ApprovedAmount
- PaidAmount
- ClaimStatus
- ServiceDate
- ReceivedDate
- ProcessedDate
- LastModifiedDate

Include valid, invalid, duplicate and updated records to demonstrate data engineering scenarios.

Do not use real patient information or protected health information.

## 7. PySpark Coding Standards

Use consistent DataFrameReader and DataFrameWriter syntax.

Reading example:

```python
df = (
    spark.read
    .format("csv")
    .option("header", "true")
    .option("inferSchema", "true")
    .load(source_path)
)
```

Writing example:

```python
(
    df.write
    .format("delta")
    .mode("append")
    .saveAsTable(target_table)
)
```

Use explicit schemas in production ingestion code.

Additional requirements:

- Avoid shortcut methods such as `.csv()`, `.json()` and `.parquet()`.
- Use reusable functions.
- Use meaningful variable names.
- Include type hints where applicable.
- Implement structured logging and exception handling.
- Avoid hardcoded credentials.
- Avoid unnecessary collect() operations.
- Implement idempotent data processing.
- Use Databricks-compatible Python notebook source files where notebook execution is required.
- Keep reusable Python modules separate from executable notebooks.

## 8. Security and Governance

Demonstrate the following Unity Catalog capabilities:

- Catalog and schema permissions.
- Role-based data access.
- Row-level security.
- Column masking.
- Data lineage.
- Audit logging.
- Managed identity-based storage access.
- Data classification.

## 9. Implementation Milestones

1. Repository and folder structure.
2. Configuration and reusable components.
3. Synthetic healthcare claims data generation.
4. Bronze batch ingestion.
5. Silver transformations.
6. Gold aggregations.
7. Data quality and exception handling.
8. Change Data Capture.
9. Slowly Changing Dimensions.
10. Streaming ingestion.
11. Lakeflow Spark Declarative Pipelines.
12. Lakeflow Jobs orchestration.
13. Unity Catalog security and governance.
14. Performance optimization.
15. Azure AI Search integration.
16. Power BI integration.
17. CI/CD and deployment automation.

## 10. Development Instructions

This project is intended for practical implementation, enterprise architecture demonstration and technical interview preparation.

Work incrementally, one milestone at a time.

For every milestone:

- Explain the business scenario.
- Explain the technical implementation.
- Generate executable code.
- Provide execution instructions.
- Provide expected results.
- Provide validation and testing steps.
- Wait for my approval before proceeding to the next milestone.

Do not generate the entire implementation at once.

Do not provision Azure resources, deploy workloads, start compute, push Git commits or perform chargeable operations without my explicit approval.

## 11. Immediate Task

Start with Milestone 1 only.

Inspect the existing repository and README.md. Preserve existing content unless changes are necessary.

Create the proposed folder structure with appropriate placeholder files, basic configuration templates and documentation.

Do not implement Bronze, Silver or Gold processing yet.

After completing Milestone 1, show the generated folder structure, summarize the changes and wait for my approval.