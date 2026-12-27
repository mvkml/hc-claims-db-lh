from pathlib import Path
import yaml


def get_current_nb_path(dbutils)->Path:
    current_path = Path(__file__).resolve()

    for parent in current_path.parents:
        config_root = parent / "01_configuration"
        if config_root.is_dir():
            print(f"Found config root at {config_root}")
            return parent
    raise Exception("Configuration root not found")