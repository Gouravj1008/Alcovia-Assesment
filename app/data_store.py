
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"


def load_json(filename: str):
    """Load and return data from a JSON file."""

    file_path = DATA_DIR / filename

    try:
        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        raise FileNotFoundError(
            f"Data file not found: {filename}"
        )

    except json.JSONDecodeError:
        raise ValueError(
            f"Invalid JSON format in file: {filename}"
        )
