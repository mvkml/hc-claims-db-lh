"""Environment settings: catalog, schemas and storage paths for dev, test and prod.

Type: reusable Python module (import it, do not run it as a notebook).
Values live in environments/<name>.json. Never put credentials in those files:
storage access uses managed identity through Unity Catalog.

Example:
    config = load_environment_config("dev")
    config.table_name("bronze", "ub04_claims")
    # healthcare_claims_dev.bronze.ub04_claims
"""

import json
from dataclasses import dataclass
from pathlib import Path

ENVIRONMENTS_FOLDER = Path(__file__).resolve().parent / "environments"
VALID_ENVIRONMENTS = ("dev", "test", "prod")


@dataclass(frozen=True)
class EnvironmentConfig:
    """Settings for one environment."""

    environment: str
    catalog: str
    schemas: dict[str, str]
    storage_account: str
    landing_container: str
    checkpoint_container: str

    def table_name(self, layer: str, table: str) -> str:
        """Return the full catalog.schema.table name for a layer."""
        if layer not in self.schemas:
            raise ValueError(f"Unknown layer '{layer}'. Use one of: {', '.join(self.schemas)}")
        return f"{self.catalog}.{self.schemas[layer]}.{table}"

    def landing_path(self, folder: str) -> str:
        """Return the storage path where raw source files arrive."""
        return self._storage_path(self.landing_container, folder)

    def checkpoint_path(self, folder: str) -> str:
        """Return the storage path for streaming checkpoints."""
        return self._storage_path(self.checkpoint_container, folder)

    def _storage_path(self, container: str, folder: str) -> str:
        if self.storage_account.startswith("<"):
            raise ValueError(
                f"Storage account is not set for '{self.environment}'. "
                f"Update environments/{self.environment}.json."
            )
        return f"abfss://{container}@{self.storage_account}.dfs.core.windows.net/{folder}"


def load_environment_config(environment: str) -> EnvironmentConfig:
    """Load settings for dev, test or prod. There is no default, so prod is never used by accident."""
    if environment not in VALID_ENVIRONMENTS:
        raise ValueError(
            f"Unknown environment '{environment}'. Use one of: {', '.join(VALID_ENVIRONMENTS)}"
        )

    config_path = ENVIRONMENTS_FOLDER / f"{environment}.json"
    settings = json.loads(config_path.read_text(encoding="utf-8"))
    storage = settings["storage"]

    return EnvironmentConfig(
        environment=settings["environment"],
        catalog=settings["catalog"],
        schemas=settings["schemas"],
        storage_account=storage["account"],
        landing_container=storage["landing_container"],
        checkpoint_container=storage["checkpoint_container"],
    )
