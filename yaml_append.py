import yaml
import os


def append_to_yaml_log(path, entry_data):

    """
    Appends a new entry to a YAML log file.

    Parameters:
    -----------
    path : str
        The file path to the YAML log file.
    entry_data : dict
        The data to be appended to the log.

    Functionality:
    - Checks if the YAML file exists.
    - If it exists, loads its content safely; if not, starts with an empty list.
    - Appends the new entry to the list.
    - Writes the updated list back to the YAML file using UTF-8 encoding.

    """

    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as file:
            try:
                log_entries = yaml.safe_load(file) or []
            except yaml.YAMLError as e:
                print(f"YAML parsing error: {e}")
                log_entries = []
    else:
        log_entries = []

    log_entries.append(entry_data)

    with open(path, "w", encoding="utf-8") as file:
        yaml.dump(log_entries, file, allow_unicode=True, default_flow_style=False)
