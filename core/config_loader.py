import yaml
import os


def load_config(path: str = "config.yaml") -> dict:
    """
    Reads config.yaml and returns settings as a dictionary.
    Raises a clear error if file is missing or broken.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"Config file not found: {path}")

    with open(path, "r") as f:
        config = yaml.safe_load(f)

    if config is None:
        raise ValueError("config.yaml is empty")

    return config


# ── Test it ───────────────────────────────────────────
if __name__ == "__main__":
    config = load_config()
    print("Config loaded successfully")
    print(config)