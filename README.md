# Healthcare Claims Lakehouse

**Project:** `hc-claims-db-lh`

A reference data engineering project for healthcare insurance claims, built with Azure Databricks, PySpark, Delta Lake and Unity Catalog.

All claims data is synthetic. Never add real patient information or protected health information to this repository.

## Claim types

| Claim type | Used for |
|---|---|
| UB-04 | Institutional and hospital claims |
| HCFA/CMS-1500 | Professional and physician claims |
| Dental | Dental insurance claims |

## Architecture

```text
Source files  ->  Bronze       ->  Silver              ->  Gold
CSV, JSON,        raw claims,      cleaned, validated,     summaries for Power BI
Parquet           unchanged        deduplicated            and Azure AI Search
```

## Folders

| Folder | Contents | Type |
|---|---|---|
| `01_configuration` | Environment and claims settings | Python modules (`.py`) |
| `02_common` | Shared functions, logging and error handling | Python modules (`.py`) |
| `03_bronze` | Raw ingestion | Notebooks (`.ipynb`) |
| `04_silver` | Cleaning and validation | Notebooks (`.ipynb`) |
| `05_gold` | Business summaries | Notebooks (`.ipynb`) |
| `06_data_quality` | Validation rules and duplicate detection | Python modules (`.py`) |
| `07_integration` | Azure AI Search and external systems | Notebooks (`.ipynb`) |
| `08_orchestration` | Master pipeline | Notebooks (`.ipynb`) |
| `09_testing` | Unit and integration tests | Notebooks (`.ipynb`) |
| `sample_data` | Synthetic claims, by claim type | Data |
| `docs` | Project documentation | Documents |
| `resources` | Databricks job and pipeline definitions | YAML |

## Environments

| Environment | Catalog | Settings file |
|---|---|---|
| dev | `healthcare_claims_dev` | `01_configuration/environments/dev.json` |
| test | `healthcare_claims_test` | `01_configuration/environments/test.json` |
| prod | `healthcare_claims` | `01_configuration/environments/prod.json` |

Each catalog has `bronze`, `silver` and `gold` schemas.

Before using an environment, replace the `<...>` placeholders:

1. The storage account name in its settings file. Use the account name only, not the URL.
2. The workspace URL in `databricks.yml`.

Do not store credentials in this repository. Storage access uses managed identity through Unity Catalog.

## Importing shared modules

Python cannot import from a folder whose name starts with a number, so `import 02_common` fails. Add the folder to the Python path, then import the module by name. From a notebook in a folder such as `03_bronze`:

```python
import os
import sys

project_root = os.path.abspath("..")
sys.path.append(os.path.join(project_root, "01_configuration"))

from environment_config import load_environment_config

config = load_environment_config("dev")
print(config.table_name("bronze", "ub04_claims"))
# healthcare_claims_dev.bronze.ub04_claims
```

## Local setup

Requires Python 3.12 and Java 17 or 21. On Windows:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
nbstripout --install --attributes .gitattributes
```

The last command clears notebook results when you commit, so claims data does not reach Git. Run it once in each clone.

## Milestones

1. Repository and folder structure (current)
2. Configuration and reusable components
3. Synthetic healthcare claims data generation
4. Bronze batch ingestion
5. Silver transformations
6. Gold aggregations
7. Data quality and exception handling
8. Change Data Capture
9. Slowly Changing Dimensions
10. Streaming ingestion
11. Lakeflow Spark Declarative Pipelines
12. Lakeflow Jobs orchestration
13. Unity Catalog security and governance
14. Performance optimization
15. Azure AI Search integration
16. Power BI integration
17. CI/CD and deployment automation

The full project specification is in [about_project.md](about_project.md).
