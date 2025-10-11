"""musescore-tools CLI common functions implementation."""

# Imports
import yaml


# Functions
def save_yaml(yaml_file: str, yaml_data: dict) -> None:
    """Function to save a yaml file."""
    with open(yaml_file, "w", encoding="utf8") as fd:
        yaml.dump(yaml_data, fd, default_flow_style=False, sort_keys=False)


def load_yaml(yaml_file: str) -> dict:
    """Function to load a yaml file."""
    with open(yaml_file, "r", encoding="utf8") as fd:
        yaml_data = yaml.safe_load(fd)

    return yaml_data
